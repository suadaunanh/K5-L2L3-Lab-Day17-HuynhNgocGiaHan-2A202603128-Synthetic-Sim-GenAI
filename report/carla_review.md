# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Chập tối, đèn đường sáng, đúng mặt trời −8°. Mặt đường chỉ hơi bóng, không thấy hạt mưa hay vũng nước, sương gần như không có, nên chưa ra mưa 42. Xe buýt Fuso Rosa nằm ngang nhưng chắn chéo qua vạch vàng giữa đường như bị thả vào. Theo cỡ box, xe chỉ cách camera khoảng 6 m, gần hơn mức 10–12 m. Một người lớn đi ngang trước xe, thấy rõ toàn thân. Đường vắng, không có xe con phía trước như kịch bản.
- Nhận xét nhãn: Box và mask bus #1 (vis 0,99) sát thân xe, box lố sang phải để lấy gương chiếu hậu, chấp nhận được. Box person #3 (vis 1,0) sát người, mask khớp dáng. Giữ cả hai. 14 đối tượng còn lại (11 car, 3 person) có bbox null và vis 0, cần lọc khỏi tập train. Không thấy vật lộ ra mà thiếu nhãn.
- Cần cải thiện kịch bản: Tăng mưa lên 70–80, bật wetness để có vũng nước phản chiếu đèn. Lùi xe buýt ra 10–12 m và cho đỗ trong làn hoặc ở trạm thay vì chắn ngang vạch giữa. Spawn một xe con chạy trước, cách 15–25 m.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đêm, có đèn đường và tường đá bên phải. Mặt đường có vệt phản chiếu đèn, dấu hiệu ướt rõ hơn ảnh 01 nhưng vẫn không thấy hạt mưa. Lỗi rõ nhất là cây xuyên qua thân xe buýt: tán cây mọc ra từ cửa sổ. Đầu xe cắm vào tường, bánh sau leo lên vỉa hè. Xe cách khoảng 5 m. Người đứng sát bánh trước, thấy toàn thân.
- Nhận xét nhãn: Box bus #1 (vis 0,94) bao đủ thân xe. Vis bị giảm vì cây đâm xuyên, không phải vì bị che thật, nên con số này sai về ý nghĩa. Box person #3 (vis 1,0) sát. Có tới 39 đối tượng bbox null (29 car, 10 person), cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm bước kiểm tra va chạm khi spawn: bỏ vị trí xe buýt chồng lên cây, tường hoặc vỉa hè. Nên loại ảnh này khỏi tập train vì hình học sai (vật xuyên vật).

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư thoáng, có cột đèn và đèn giao thông, thấy hơi mờ sương ở nền xa, gần với sương 12. Mặt đường khô, không thấy mưa. Xe buýt nằm ngang giữa giao lộ, cách khoảng 6 m. Người đi giữa hai bánh xe, thấy rõ. Ngã tư mà không có xe nào chạy, khác với mức 40 xe.
- Nhận xét nhãn: Box và mask bus #1 (vis 0,99) và person #3 (vis 1,0) đều sát. Chỉ 5 car bbox null, cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ở ngã tư nên cho xe con dừng đèn đỏ hai bên hoặc xe cắt ngang để có mật độ thật. Bật mưa và wetness để khớp kịch bản.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đêm, đèn đường, hàng cây bên vỉa hè. Thân cây che phần đuôi xe buýt, đuôi xe đè lên vỉa hè. Người đứng giữa thân cây và bánh sau, sát mép vỉa hè chứ không băng qua đường. Xa bên phải có xe con đỏ đang đỗ. Đường khô, không thấy mưa.
- Nhận xét nhãn: Box bus #1 (vis 0,93, bị thân cây che) và person #3 (vis 1,0) sát. Car #16 (vis 1,0, box 129×39) có nhãn đúng: giữ. 34 đối tượng bbox null, cần lọc.
- Cần cải thiện kịch bản: Đặt người ở giữa làn đường hoặc trên vạch qua đường thay vì sát vỉa hè. Giữ ảnh này làm ca có vật che (cây) nhưng đặt đuôi xe buýt xuống lòng đường.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất gần, chỉ khoảng 4,7 m, chiếm gần hết khung hình. Bánh trước leo lên vỉa hè lát gạch cạnh chậu hoa. Đêm, có nhà cao tầng sáng đèn. Mặt đường khô. Người đứng trước xe, toàn thân rõ.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (vis 1,0) sát. Car #4 chỉ là một dải 77×5 px dưới gầm xe, vis 0,012: quá nhỏ, nên lọc. 9 đối tượng bbox null, cần lọc.
- Cần cải thiện kịch bản: Đặt ngưỡng khoảng cách tối thiểu 10 m giữa xe buýt và camera. Không spawn xe buýt khi có bánh nằm trên vỉa hè.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Khu dân cư, nhà mái ngói, đèn đường. Đường khô, không có mưa. Xe buýt nằm ngang trên đường, cách khoảng 5,4 m, đầu xe hơi lấn qua lề. Người đi ở nửa phải, gần bánh trước. Không có xe con nào.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (vis 1,0) sát, mask khớp. 10 đối tượng bbox null, cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ảnh gần như trùng bố cục với ảnh 01 và 03 (cùng góc nhìn, cùng người). Nên đổi góc xe buýt (lệch 20–45°) và đổi người đi bộ để tăng đa dạng.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Đêm, thấy rõ vệt đỏ của đèn hậu phản chiếu trên mặt đường, dấu hiệu ướt khá tốt. Bên trái có xe con màu đen đang đỗ. Xe buýt nằm ngang chắn đường, cách khoảng 6 m. Người đi trước xe. Nền là toà nhà đỏ.
- Nhận xét nhãn: Car #12 (vis 0,94) sát, giữ. Car #7 chỉ lộ 82×18 px qua gầm xe buýt, vis 0,18: lọc hoặc gắn cờ occluded, vì cao dưới 20 px. Box bus #1 và person #3 sát. 10 đối tượng bbox null.
- Cần cải thiện kịch bản: Ảnh có xe con thật nên giữ. Thêm frame cho xe con chạy chứ không chỉ đỗ, và cho người bị xe buýt che một phần khi đi ra.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Trong đường hầm hoặc gầm cầu có trần, đèn huỳnh quang. Đuôi xe buýt cắm vào cột bê tông, đầu xe cắm vào tường gạch. Mặt đường có vũng nước phản chiếu, nhưng đây là chỗ có mái che nên vũng nước là vô lý. Người đi gần cột, bánh sau.
- Nhận xét nhãn: Box bus #1 (vis 0,99) bao cả phần đã cắm vào cột, nên vis không phản ánh vật bị xuyên. Car #2 chỉ là dải 38×9 px dưới gầm, vis 0,03: lọc. Person #3 (vis 1,0) sát. 18 đối tượng bbox null.
- Cần cải thiện kịch bản: Tắt wetness hoặc vũng nước khi camera ở trong hầm. Kiểm tra va chạm xe buýt với cột và tường. Ảnh này nên loại.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Đêm, dãy nhà trắng bên phải. Đầu xe buýt sát tường nhà, gần như chạm vào. Đường khô, nền xa hơi mờ. Xe cách khoảng 5,5 m. Người đi gần bánh trước, toàn thân rõ.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (vis 1,0) sát. 6 đối tượng bbox null, cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Đường hẹp không đủ chỗ cho xe buýt nằm ngang. Nên chọn điểm spawn ở đường rộng hoặc cho xe buýt nằm dọc làn bên cạnh.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong ở khu dân cư, có bãi cỏ và cây. Đuôi xe buýt bị nhoè như có bóng mờ (nhiều khả năng do motion blur). Xe nằm chéo qua khúc cua, đầu xe lấn lên cỏ. Người đi sát bánh sau, chân trùng với bánh xe. Mặt đường ướt nhẹ.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 (vis 1,0) sát. Mask người chồng lên bánh xe đúng thứ tự (người ở trước). Chỉ 3 đối tượng bbox null.
- Cần cải thiện kịch bản: Tắt motion blur hoặc giảm shutter khi đứng yên để tránh vệt mờ giả. Không đặt xe buýt ở khúc cua có bánh trên cỏ.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường rộng, tường gạch, cây lá vàng, đèn đường. Mặt đường có ánh phản chiếu, ướt nhẹ. Xe buýt nằm ngang, cách khoảng 6,2 m. Người đi ở giữa hai bánh, thấy rõ. Cả cảnh chỉ có đúng 3 đối tượng, quá vắng.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (vis 1,0) sát. 1 car bbox null, cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Tăng mật độ: thêm 5–10 xe chạy trong tầm nhìn và 3–5 người trên vỉa hè. Có thể giữ ảnh làm ca cơ bản.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt rất gần (khoảng 4,9 m), chiếm hết bề ngang ảnh. Khu chung cư, nhà để xe. Người đi trước bánh sau, chồng lên bánh xe. Đường khô.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 (vis 1,0) sát, mask người tách đúng khỏi bánh xe. 34 đối tượng bbox null, cần lọc.
- Cần cải thiện kịch bản: Lùi xe buýt về 10–12 m. Nếu muốn ca cận cảnh thì nên ghi thành một kịch bản riêng.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đêm, tường đá bên phải bị một đốm sáng chói rất mạnh (đèn chiếu vào tường), trông giả. Đầu xe buýt gần chạm tường. Xa bên trái, sau đuôi xe, thấy một xe con. Người đi giữa đường trước xe.
- Nhận xét nhãn: Car #17 (box 23×29, vis 0,27) vừa trên ngưỡng 20 px: giữ và gắn cờ occluded. Car #2 là dải 80×6 px dưới gầm, vis 0,03: lọc. Bus #1 (vis 0,99) và person #3 sát. 24 đối tượng bbox null.
- Cần cải thiện kịch bản: Giảm cường độ hoặc đổi hướng đèn chiếu vào tường để bớt đốm chói. Giữ xe con ở xa vì đây là vật bị che một phần, có ích.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Đêm, cột đèn bên trái, tường bên phải. Bên phải có xe con đỏ, bị mép ảnh cắt một phần. Đường khô. Xe buýt nằm ngang, cách khoảng 5,5 m. Người đi giữa hai bánh.
- Nhận xét nhãn: Car #14 (vis 0,97, box chạm mép phải) có nhãn đúng: giữ, ghi chú bị cắt mép. Bus #1 và person #3 sát. 30 đối tượng bbox null.
- Cần cải thiện kịch bản: Cho xe con chạy về phía camera, bật đèn pha để có ca chói đèn ngược chiều trong mưa.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Đường cạnh tường đá, nền tối. Người đứng ngay đầu xe buýt, chồng lên bánh trước. Đầu xe sát tường. Mặt đường hơi ướt. Không có xe nào khác dù có 30 car trong danh sách.
- Nhận xét nhãn: Box person #3 (vis 1,0) sát. Mask người tách khỏi đầu xe đúng. Bus #1 (vis 0,98) sát. 41 đối tượng bbox null, nhiều nhất lô: lọc.
- Cần cải thiện kịch bản: Ca này gần với tình huống người bước ra từ đầu xe buýt, nên có thêm frame người ló ra một nửa từ sau đầu xe (vis 0,3–0,6).

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Khu dân cư có bãi cỏ, ghế đá, bụi cây. Ngoài người chính, có thêm một phụ nữ áo xanh đứng trên lề phải: là ảnh hiếm hoi có người thứ hai với ngoại hình khác. Xe buýt cách khoảng 5,3 m. Đèn chiếu sáng mặt đường, hơi ướt.
- Nhận xét nhãn: Person #3 (vis 1,0) và person #7 (vis 1,0, box 53×187) đều sát, giữ. Bus #1 (vis 0,98) sát. 4 đối tượng bbox null.
- Cần cải thiện kịch bản: Ảnh tốt về đa dạng người. Nên tăng số người đi bộ khác nhau ở mọi frame, không chỉ dùng một model người.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Xe buýt gần (khoảng 5,1 m). Nền là tường gạch, cây. Người đứng sát đuôi xe, cạnh bánh sau. Mặt đường có vệt sáng phản chiếu.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,0) sát. 1 car bbox null. Không thiếu nhãn.
- Cần cải thiện kịch bản: Cảnh chỉ có 3 đối tượng, quá vắng. Thêm xe chạy và người trên vỉa hè.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Xe buýt gần nhất lô, khoảng 4,6 m. Hàng rào gỗ, cây. Trên đường có mũi tên rẽ, là đoạn trước giao lộ. Người đi giữa hai bánh, toàn thân rõ. Mặt đường hơi ướt.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,0) sát. 26 đối tượng bbox null, cần lọc.
- Cần cải thiện kịch bản: Ở làn có mũi tên rẽ nên có xe chờ rẽ phía trước. Lùi xe buýt ra 10–12 m.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có đèn giao thông đỏ, dãy nhà gạch sáng đèn cửa sổ, nền đẹp và thật. Mặt đường có vũng phản chiếu nhẹ. Xe buýt nằm ngang giữa giao lộ. Người đi trước xe. Đèn đỏ nhưng không có xe nào dừng chờ.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,0, box 27×126) sát. 4 car bbox null.
- Cần cải thiện kịch bản: Thêm xe con dừng chờ đèn đỏ ở các làn để hợp lý hơn.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới cầu cạn, có trụ cầu bên phải. Đầu xe buýt sát trụ cầu. Mặt đường dưới cầu vẫn bóng ướt, không hợp lý vì có mái che. Người đi sát bánh trước.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,0) sát. 14 đối tượng bbox null.
- Cần cải thiện kịch bản: Khi đặt cảnh dưới cầu nên giảm wetness, hoặc chuyển cảnh ra đường trống để thấy mưa.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Cầu cạn phía sau. Bên trái có xe con đen bật đèn pha, bị đuôi xe buýt che một nửa: đây là ca che khuất hay nhất của xe con. Người đi gần đuôi xe. Mặt đường có ánh phản chiếu.
- Nhận xét nhãn: Car #4 (vis 0,58, box 129×77) có nhãn sát: giữ, gắn occluded. Car #2 chỉ 6×2 px, vis 0,001: lọc. Bus #1 và person #3 sát.
- Cần cải thiện kịch bản: Giữ ảnh. Tạo thêm frame xe con chạy ra từ sau xe buýt với vis 0,2–0,8.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm có đèn trần. Cột bê tông bên trái che đuôi xe buýt (vis 0,86). Ánh sáng tối hơn các ảnh khác. Người đi trước đầu xe, rõ nét.
- Nhận xét nhãn: Bus #1 (vis 0,86) bao phần thấy được, mép trái box nằm sát cột. Person #3 (vis 1,0) sát. 19 đối tượng bbox null.
- Cần cải thiện kịch bản: Trong hầm không có mưa, nên ghi riêng là kịch bản hầm. Giữ làm ca che khuất bởi cột.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới cầu cạn khung sắt vàng. Đầu xe buýt cắm vào mặt tiền toà nhà có cửa cuốn xanh. Mặt đường sáng, khô, không thấy mưa. Người đi giữa hai bánh.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,0) sát. 1 car bbox null. Không thiếu nhãn.
- Cần cải thiện kịch bản: Kiểm tra va chạm xe buýt với nhà. Ảnh này hình học sai nên loại.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Bãi đỗ xe ngầm hoặc hầm. Cột bê tông lớn che giữa thân xe buýt, cắt xe làm hai phần (vis 0,66, thấp nhất về bus). Người đứng trong bóng tối của cột, gần như không thấy bằng mắt trong ảnh RGB.
- Nhận xét nhãn: Person #3 có vis 1,0 vì không bị vật nào che, nhưng thực tế gần như tàng hình do tối: visibility không tính độ sáng. Nên giữ làm ca khó và ghi chú ánh sáng yếu. Box bus #1 trải qua cả cột, đúng quy tắc mỗi vật một box. 1 car bbox null.
- Cần cải thiện kịch bản: Giữ làm ca khó (người trong bóng tối, xe bị cột chia đôi). Thêm thuộc tính độ sáng (brightness) vào nhãn để lọc theo độ khó.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Có vạch qua đường: là ảnh duy nhất người băng qua đúng vạch, đúng kịch bản nhất. Xa bên phải có xe con đỏ, bị đầu xe buýt che một phần. Ảnh tối hơn, mặt đường tối, không thấy mưa.
- Nhận xét nhãn: Car #6 (vis 0,46) có nhãn sát: giữ, gắn occluded. Car #2 chỉ 3×3 px, vis 0,002: lọc. Bus #1 (vis 0,99) và person #3 (vis 1,0) sát. 13 đối tượng bbox null.
- Cần cải thiện kịch bản: Ưu tiên spawn tại vạch qua đường như ảnh này. Dùng nó làm mẫu cho cả lô.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới cầu cạn, khung sắt vàng như ảnh 23, nền bị lặp lại. Đầu xe buýt cắm vào cửa hàng. Mặt đường bóng ướt. Người đi trước xe.
- Nhận xét nhãn: Car #4 chỉ 9×4 px ở xa bên trái, vis 1,0 nhưng dưới 20 px: lọc. Bus #1 (vis 0,99) và person #3 (vis 1,0) sát. 4 đối tượng bbox null.
- Cần cải thiện kịch bản: Tránh lấy nhiều frame ở cùng một điểm cầu cạn. Thêm kiểm tra va chạm với nhà.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Ngõ hẹp rất tối, tường bên trái che đuôi xe buýt (vis 0,80). Người đứng trong vùng tối gần đuôi xe, khó thấy. Mặt đường có vệt phản chiếu đèn.
- Nhận xét nhãn: Bus #1 (vis 0,80) và person #3 (vis 1,0) sát. Như ảnh 24, vis 1,0 nhưng người khó thấy do tối. 12 đối tượng bbox null.
- Cần cải thiện kịch bản: Giữ làm ca tối. Nhưng xe buýt nằm ngang trong ngõ hẹp là không thật: đổi thành xe buýt nằm dọc, người bước ra từ sau xe.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Khu nhà cao tầng. Ngoài người chính đứng ở đầu xe, có thêm một người áo kẻ caro đứng trên lề phải. Xe buýt gần, khoảng 5 m. Mặt đường hơi ướt.
- Nhận xét nhãn: Person #29 (vis 1,0, box 40×92) có nhãn sát: giữ. Person #3 và bus #1 sát. 35 đối tượng bbox null.
- Cần cải thiện kịch bản: Ảnh tốt về đa dạng người. Nên có thêm trẻ em và người mặc áo mưa, cầm ô cho đúng đêm mưa.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư có đèn giao thông và cột đèn. Bánh trước xe buýt chạm mép vỉa hè bên phải. Người đi gần bánh sau. Mặt đường có ánh phản chiếu.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,0) sát. 10 đối tượng bbox null.
- Cần cải thiện kịch bản: Kiểm tra va chạm bánh xe với vỉa hè. Thêm xe chạy qua ngã tư.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Đường cạnh tường đá với đốm sáng chói như ảnh 13. Đầu xe buýt chạm tường. Người đi trước đầu xe. Đường khô.
- Nhận xét nhãn: Car #2 là dải 81×11 px dưới gầm, vis 0,09: lọc. Bus #1 (vis 0,99) và person #3 (vis 1,0) sát. 34 đối tượng bbox null.
- Cần cải thiện kịch bản: Giảm đốm chói trên tường. Lùi xe buýt khỏi tường và ra xa camera 10–12 m.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất: (1) Mưa 42 hầu như không thể hiện: không ảnh nào thấy hạt mưa, chỉ một số có mặt đường bóng ướt, còn ảnh trong hầm hoặc dưới cầu (08, 20) lại có vũng nước vô lý. (2) Xe buýt đặt sai: gần như lần nào cũng nằm ngang, vuông góc với camera (chỉ ảnh 10 nằm chéo ở khúc cua), cách chỉ khoảng 4,6–6,2 m (ước từ cỡ box, FOV 90°) thay vì 10–12 m, và nhiều lần xuyên vào cây, tường, cột, nhà hoặc leo vỉa hè (02, 04, 05, 08, 09, 10, 23, 26, 29, 30). (3) Thiếu đa dạng và mật độ: người đi bộ chính là cùng một model trong cả 30 ảnh, chỉ ảnh 16 và 28 có thêm người khác. Người chính không bao giờ bị vật che (vis luôn 1,0), kể cả ở ảnh 24 và 27, nơi người gần như không thấy vì tối. Trong tầm nhìn rất ít xe: chỉ 6/30 ảnh có xe con nhìn rõ (04, 07, 13, 14, 21, 25), dù danh sách nhãn mỗi ảnh có tới hàng chục car. Số xe đó có được spawn, nhưng nằm ngoài khung hình hoặc bị che hoàn toàn, nên thành bbox null (tới 41 đối tượng trong ảnh 15). Ngoài ra nhãn còn nhiều dải xe con chỉ vài pixel dưới gầm xe buýt (ảnh 05, 08, 13, 30…), cần lọc tự động.
- Tình huống còn thiếu: Người ló ra một phần từ sau xe buýt (vis 0,2–0,7), vốn là mục tiêu chính của kịch bản: không ảnh nào có person bị che một phần; các person ngoài người chính hoặc thấy rõ (16, 28) hoặc bbox null. Trẻ em. Xe con chạy trước như kịch bản yêu cầu. Đèn pha ngược chiều chói trong mưa. Người mặc áo mưa hoặc cầm ô. Xe buýt đỗ ở trạm hoặc dọc làn. Xe buýt lệch khỏi phương ngang đường (gần 0° ở mọi ảnh trừ ảnh 10).
- Đề xuất kịch bản cho lần chạy sau: Bật wetness và tăng mưa lên 70–80, cảnh mưa chỉ chọn ngoài trời; cảnh hầm/gầm cầu tách thành kịch bản riêng, tắt wetness. Đặt xe buýt cách 10–12 m với góc thay đổi 0–45° so với phương ngang đường, có kiểm tra va chạm (cây, tường, vỉa hè). Dùng 5–10 model người khác nhau, có trẻ em, và cho người đi ra từ sau xe buýt theo nhiều frame (vis tăng dần). Spawn đủ xe chạy trong tầm nhìn và một xe con phía trước. Lọc nhãn tự động: bỏ bbox null, box nhỏ hơn 20 px, vis dưới 0,1. Ưu tiên điểm có vạch qua đường như ảnh 25.
