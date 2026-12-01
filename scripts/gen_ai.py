"""Sinh ảnh ứng viên G1–G5 bằng SDXL (chạy trên Apple MPS, CUDA hoặc CPU).

Ảnh và provenance ghi vào out/gen/ (tính từ thư mục đang đứng). Chọn ảnh tốt rồi chép sang ai_images/.
    python scripts/gen_ai.py --per-group 8
    python scripts/gen_ai.py --groups g2 --per-group 4 --seed-offset 100

Colab (Runtime → T4 GPU): ô 1 chạy `!pip install -q diffusers transformers accelerate`,
ô 2 dán nguyên file này, ô 3 chạy `!cd out && zip -qr ../gen.zip gen` rồi tải gen.zip ở thanh Files.
"""
import argparse
import json
from pathlib import Path

import torch
from diffusers import StableDiffusionXLPipeline

MODEL = "stabilityai/stable-diffusion-xl-base-1.0"
STYLE = ("realistic dashcam photo, forward-facing camera mounted on a car windshield, "
         "eye-level road view, photorealistic, natural proportions, sharp focus")
NEGATIVE = ("cartoon, illustration, painting, 3d render, distorted body, extra limbs, deformed face, "
            "warped wheels, melted cars, duplicate objects, text, watermark, logo, aerial view, top-down view")
PROMPTS = {
    "g1": "Vietnamese residential street, a parked city bus at the curb, a small child stepping out "
          "from behind the bus into the road, houses with balconies, motorbikes parked, daytime",
    "g2": "Hanoi street at night, heavy rain, a pedestrian with umbrella crossing the road in front of the car, "
          "wet asphalt with reflections of street lights and headlights, cars and a bus ahead",
    "g3": "narrow Vietnamese alley in daytime, parked cars along the walls, several people walking, "
          "tube houses, electric wires overhead, motorbikes",
    "g4": "Vietnamese road in dense fog, a bus and cars ahead with headlights on, a person standing on the "
          "roadside, low visibility, gray morning",
    "g5": "crowded Vietnamese city street at rush hour, city buses, cars, pedestrians crossing, "
          "many motorbikes with riders, Ho Chi Minh City, late afternoon",
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--groups", nargs="+", default=list(PROMPTS))
parser.add_argument("--per-group", type=int, default=8)
parser.add_argument("--seed-offset", type=int, default=0)
parser.add_argument("--steps", type=int, default=30)
parser.add_argument("--size", type=int, nargs=2, default=(1024, 576), metavar=("W", "H"))
args, _ = parser.parse_known_args()  # Colab/Jupyter tự thêm đối số -f

device = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
pipe = StableDiffusionXLPipeline.from_pretrained(
    MODEL, torch_dtype=torch.float16 if device != "cpu" else torch.float32,
    variant="fp16", use_safetensors=True).to(device)

out = Path("out/gen")
out.mkdir(parents=True, exist_ok=True)
log_path = out / "provenance.json"
log = json.loads(log_path.read_text()) if log_path.exists() else []
for group in args.groups:
    for i in range(args.per_group):
        seed = 1729_000 + int(group[1]) * 1000 + args.seed_offset + i
        name = f"{group}_s{seed}.png"
        prompt = f"{STYLE}, {PROMPTS[group]}"
        image = pipe(prompt, negative_prompt=NEGATIVE, width=args.size[0], height=args.size[1],
                     num_inference_steps=args.steps, guidance_scale=6.5,
                     generator=torch.Generator("cpu").manual_seed(seed)).images[0]
        image.save(out / name)
        log = [row for row in log if row["file"] != name] + [{
            "file": name, "group": group, "model": MODEL, "prompt": prompt, "negative": NEGATIVE,
            "seed": seed, "steps": args.steps, "guidance_scale": 6.5, "size": list(args.size), "device": device}]
        log_path.write_text(json.dumps(log, indent=2, ensure_ascii=False))
        print(name, flush=True)
