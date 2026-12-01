"""Gán nhãn sơ bộ ảnh ai_images/ bằng Faster R-CNN (COCO), ghi ai_images/boxes.xml và overlay để rà.

Sau đó rà và sửa tay: python scripts/label_ai.py --resume ai_images/boxes.xml
    python scripts/prelabel_ai.py [--fixes fixes.json]
fixes.json: {"ten_anh.png": {"drop": [chỉ số box], "add": [[label, x1, y1, x2, y2, occluded]],
             "occluded": [chỉ số box]}}
"""
import argparse
import json
from pathlib import Path
import sys

import torch
from PIL import Image, ImageDraw
from torchvision.models.detection import (FasterRCNN_ResNet50_FPN_V2_Weights,
                                          fasterrcnn_resnet50_fpn_v2)
from torchvision.ops import nms

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import write_xml  # noqa: E402

COCO_TO_ROAD = {1: "person", 3: "car", 8: "car", 6: "bus"}  # truck → car theo quy tắc lớp
MIN_SIDE = 20
MAX_AREA = 0.35
COLORS = {"person": "red", "car": "cyan", "bus": "yellow"}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--score", type=float, default=0.6)
parser.add_argument("--fixes", type=Path)
args = parser.parse_args()
fixes = json.loads(args.fixes.read_text()) if args.fixes else {}

weights = FasterRCNN_ResNet50_FPN_V2_Weights.COCO_V1
model = fasterrcnn_resnet50_fpn_v2(weights=weights, box_score_thresh=args.score).eval()
prep = weights.transforms()


def area(b):
    return max(0, b[2] - b[0]) * max(0, b[3] - b[1])


def inter(a, b):
    return area([max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])])


images, found = {}, {}
overlay_dir = ROOT / "out/overlay_ai"
overlay_dir.mkdir(parents=True, exist_ok=True)
for path in sorted((ROOT / "ai_images").glob("*.png")):
    image = Image.open(path).convert("RGB")
    w, h = image.size
    with torch.no_grad():
        pred = model([prep(image)])[0]
    keep = [i for i, lab in enumerate(pred["labels"].tolist()) if lab in COCO_TO_ROAD]
    boxes, scores = pred["boxes"][keep], pred["scores"][keep]
    labels = [COCO_TO_ROAD[pred["labels"][i].item()] for i in keep]
    # car và truck cùng thành "car": gộp box trùng giữa hai lớp gốc
    if len(keep):
        order = nms(boxes, scores, 0.7).tolist()
        boxes, scores, labels = boxes[order], scores[order], [labels[i] for i in order]
    rows = []
    for box, label in zip(boxes.tolist(), labels):
        x1, y1, x2, y2 = (round(max(0, box[0]), 1), round(max(0, box[1]), 1),
                          round(min(w, box[2]), 1), round(min(h, box[3]), 1))
        if x2 - x1 < MIN_SIDE or y2 - y1 < MIN_SIDE:
            continue
        if (x2 - x1) * (y2 - y1) > MAX_AREA * w * h:  # táp-lô/nắp capo của xe mình bị nhận thành car
            continue
        if label == "car" and y2 > 0.95 * h and x2 - x1 > 0.5 * w:  # nắp capo/táp-lô/cần gạt xe mình
            continue
        rows.append([label, x1, y1, x2, y2, 0])
    # tài xế/hành khách thấy qua kính xe buýt: không phải người đi bộ hay người lái xe hai bánh.
    # Chỉ xét bus: người sau ô tô con thường là người đi xe máy bị che, vẫn phải giữ.
    rows = [r for r in rows if not (r[0] == "person" and any(
        o[0] == "bus" and inter(r[1:5], o[1:5]) >= 0.9 * area(r[1:5])
        and r[4] < o[4] - 0.25 * (o[4] - o[2]) for o in rows))]
    fix = fixes.get(path.name, {})
    for i in fix.get("occluded", []):
        rows[i][5] = 1
    rows = [r for i, r in enumerate(rows) if i not in set(fix.get("drop", []))] + fix.get("add", [])
    for i, r in enumerate(rows):  # vật bị box gần camera hơn (đáy thấp hơn) che > 25% → occluded
        b = r[1:5]
        if any(o is not r and o[4] > b[3] and inter(b, o[1:5]) > 0.25 * area(b) for o in rows):
            r[5] = 1
    images[path.name] = (w, h)
    found[path.name] = [{
        "label": r[0], "bounds": [float(v) for v in r[1:5]], "occluded": str(int(r[5])),
        "attributes": {"truncated": "true" if r[1] <= 1 or r[2] <= 1 or r[3] >= w - 1 or r[4] >= h - 1
                       else "false", "source": "fixed" if path.name in fixes else "auto"}}
        for r in rows]
    draw = ImageDraw.Draw(image)
    for i, r in enumerate(rows):
        draw.rectangle(r[1:5], outline=COLORS[r[0]], width=2)
        draw.text((r[1] + 2, r[2] + 1), f"{i}{r[0][0]}{'*' if r[5] else ''}", fill=COLORS[r[0]])
    image.save(overlay_dir / path.name)
    print(path.name, " ".join(f"{i}:{r[0]}" for i, r in enumerate(rows)))

write_xml(ROOT / "ai_images/boxes.xml", "Day17-ai-images", images, found)
print(f"{sum(map(len, found.values()))} box / {len(images)} ảnh → ai_images/boxes.xml; overlay: {overlay_dir}")
