# Ảnh sinh bằng AI

- Model / công cụ: **Stable Diffusion XL base 1.0** (`stabilityai/stable-diffusion-xl-base-1.0`, giấy phép CreativeML Open RAIL++-M) chạy bằng thư viện `diffusers` trên Google Colab (GPU CUDA). Ảnh 1024×576, 30 bước, guidance 6.5, mỗi ảnh một seed cố định (1729000 + số nhóm×1000 + số thứ tự) nên sinh lại được đúng ảnh. Script: [scripts/gen_ai.py](../scripts/gen_ai.py). Model, prompt, seed và tên file gốc của từng ảnh giữ lại ghi trong [ai_images/provenance.json](../ai_images/provenance.json).

- Prompt (ghi các prompt đã dùng): mỗi prompt gồm phần chung + phần riêng của nhóm. Prompt gợi ý trong SCENARIO.md được viết rõ hơn: thêm chi tiết Việt Nam (xe máy, nhà ống, dây điện) và yêu cầu góc nhìn dashcam.
  - Phần chung: `realistic dashcam photo, forward-facing camera mounted on a car windshield, eye-level road view, photorealistic, natural proportions, sharp focus`
  - G1: `Vietnamese residential street, a parked city bus at the curb, a small child stepping out from behind the bus into the road, houses with balconies, motorbikes parked, daytime`
  - G2: `Hanoi street at night, heavy rain, a pedestrian with umbrella crossing the road in front of the car, wet asphalt with reflections of street lights and headlights, cars and a bus ahead`
  - G3: `narrow Vietnamese alley in daytime, parked cars along the walls, several people walking, tube houses, electric wires overhead, motorbikes`
  - G4: `Vietnamese road in dense fog, a bus and cars ahead with headlights on, a person standing on the roadside, low visibility, gray morning`
  - G5: `crowded Vietnamese city street at rush hour, city buses, cars, pedestrians crossing, many motorbikes with riders, Ho Chi Minh City, late afternoon`
  - Negative prompt (dùng chung): `cartoon, illustration, painting, 3d render, distorted body, extra limbs, deformed face, warped wheels, melted cars, duplicate objects, text, watermark, logo, aerial view, top-down view`

- Số ảnh sinh ra: **40** (8 ảnh/nhóm)            Số ảnh giữ lại: **25** (loại 15)

  | Nhóm | Sinh | Giữ | Loại | Lý do loại chính |
  |---|---:|---:|---:|---|
  | G1 | 8 | 4 | 4 | Góc chụp ngang từ bên đường, không phải dashcam (s1730001); đường vắng, không có xe buýt hay trẻ em (s1730004, s1730005); xe buýt chụp chính diện như ảnh quảng cáo (s1730007) |
  | G2 | 8 | 5 | 3 | Toàn cảnh bị nhoè sau kính mưa, chỉ thấy đốm đèn, không nhận ra vật nào (s1731001, s1731002); quá tối, không có người băng qua đường (s1731005) |
  | G3 | 8 | 5 | 3 | Camera đặt trên vỉa hè, có tay vịn che khung hình, sai góc nhìn (s1732001); ngõ vắng, gần như không có người và xe (s1732003); đường rộng hai làn chứ không phải ngõ hẹp (s1732005) |
  | G4 | 8 | 4 | 4 | Sương mù che hết, đường trống không có vật nào (s1733000, s1733001); gương chiếu hậu phóng to chiếm gần hết ảnh (s1733002); chỉ có một xe nhỏ dưới 20 px (s1733006) |
  | G5 | 8 | 7 | 1 | Ngược sáng mạnh, đám xe máy dồn cục ở hai bên (s1734001) |

  Gán nhãn 25 ảnh giữ lại: **233 box** (124 `person`, 86 `car`, 23 `bus`), trong đó 61 box gắn `occluded`. Theo nhóm: G1 35 box, G2 43, G3 32, G4 3, G5 120. Cách gán: dùng detector Faster R-CNN ResNet50-FPN v2 (torchvision, pretrain COCO) gán sơ bộ, đổi lớp theo quy tắc bài (truck → `car`, người lái xe máy là `person`, không gán xe máy và xe đạp, bỏ vật dưới 20 px). Sau đó rà overlay từng ảnh và sửa các lỗi lặp lại của detector: bỏ box `car` nhận nhầm táp-lô, gương, cần gạt của chính xe mình; bỏ tài xế ngồi trong xe buýt bị gán `person`; giữ người đi xe máy bị ô tô che một phần. Cuối cùng rà tay cả 25 ảnh trong `out/label_ai.html` (`label_ai.py --resume`), không thấy box nào cần sửa thêm, nên mọi box trong `boxes.xml` vẫn mang `source="auto"`. Hạn chế còn lại: xe rất mờ ở xa trong sương mù G4 (g4_03, g4_04 không có box) và người dưới 20 px trong đám đông G5 không được gán, theo quy tắc bỏ vật quá nhỏ. Script: [scripts/prelabel_ai.py](../scripts/prelabel_ai.py). File nhãn: [ai_images/boxes.xml](../ai_images/boxes.xml).

- Lỗi thường gặp ở ảnh AI:
  - **Không làm đúng tình huống chính của prompt.** Đây là lỗi nặng nhất. Không ảnh G1 nào có trẻ em bước ra từ sau xe buýt: model vẽ được xe buýt và phố, nhưng không ghép được quan hệ "trẻ em, sau xe buýt, đang bước ra". G2 hiếm khi có người cầm ô băng qua đường; người chủ yếu đứng trên vỉa hè. G4 không ảnh nào có người hoặc xe buýt; chỉ có 3 xe con, vì sương che hết hoặc model bỏ qua vật thể.
  - **Nội thất xe chiếm khung hình.** Cụm "camera mounted on a car windshield" làm model vẽ táp-lô, vô-lăng, gương chiếu hậu, có ảnh gương chiếm nửa khung (G4). Phần này vừa che cảnh vừa làm detector nhận nhầm thành `car`.
  - **Chữ giả và bối cảnh lai.** Biển hiệu, biển số xe là chữ vô nghĩa, có biển trông giống chữ Trung hoặc Thái hơn tiếng Việt. Nhà và đường đôi khi giống Thái Lan hoặc Ấn Độ hơn Việt Nam.
  - **Chi tiết nhỏ bị biến dạng.** Người và xe máy ở xa dính vào nhau thành cụm (G5), khó tách từng người để vẽ box. Bánh xe và tay chân ở xa bị méo.
  - **Không kiểm soát được bố cục.** Không chọn được khoảng cách, góc xe buýt hay số người; muốn đúng tình huống phải sinh nhiều rồi lọc, tỉ lệ giữ chỉ 25/40 (G4 chỉ 4/8).

- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn:**
    - Ảnh trông thật hơn nhiều: mưa thấy rõ hạt mưa, mặt đường ướt phản chiếu đèn (G2). Lô CARLA đặt mưa 42 nhưng gần như không thấy mưa.
    - Đúng bối cảnh Việt Nam: xe máy, nhà ống, dây điện chằng chịt, mật độ giao thông giờ tan tầm (G5 trung bình 17 box/ảnh). Lô CARLA dùng Town03 và gần như vắng xe.
    - Người đa dạng về dáng, quần áo, mũ bảo hiểm, trong khi CARLA dùng gần như một model người cho cả 30 ảnh.
    - Không có lỗi vật xuyên vật như xe buýt cắm vào tường hay cây trong lô CARLA.
  - **Kém:**
    - Không có nhãn sẵn. CARLA cho box, mask, instance và visibility chính xác theo pixel. Ảnh AI phải gán tay hoặc qua detector, nên có thể sót vật nhỏ hoặc bị che, và không có số visibility thật để lọc.
    - Không điều khiển được kịch bản. CARLA đặt được xe buýt cách 10–12 m và đặt người sau xe buýt; AI thì không tạo được đúng ca "trẻ em ló ra sau xe buýt" là ca hiếm cần nhất.
    - Không có chuỗi frame liên tiếp, không có depth hay LiDAR, và không đảm bảo hình học, tỉ lệ thật (chữ giả, xe và người méo ở xa).
    - Có rủi ro bản quyền và giấy phép model, và ảnh có thể lặp lại thiên lệch của dữ liệu huấn luyện, ví dụ bối cảnh "Đông Nam Á chung chung" thay vì Việt Nam.
  - **Kết luận:** ảnh AI hợp để bổ sung độ đa dạng về hình thức (thời tiết, bối cảnh Việt Nam, đám đông). Ảnh CARLA hợp cho các ca cần kiểm soát vị trí và nhãn chính xác. Nên kết hợp: dùng CARLA cho ca che khuất sau xe buýt, dùng AI hoặc image-to-image để đổi phong cách CARLA sang mưa thật và phố Việt Nam.
