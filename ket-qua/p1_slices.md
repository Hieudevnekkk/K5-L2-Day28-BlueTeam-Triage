# Cắt lát — Nhóm BlueTeam

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số. Lát có mẫu số dưới 30 thì ghi rõ là ít mẫu. Cùng tập hộp nhãn cho v1 và v2; một hộp được tính vào tử số khi `lab_match >= 0` (giao thức công bố: IoU BEV ≥ 0,3, tham lam, không xét class). Tổng: v1 83,4% (5683/6816), v2 79,8% (5438/6816). Số liệu tạo bằng `cat_lat.py` (gốc repo, không nộp).

Cột "Mất" = số hộp v1 khớp nhưng v2 không khớp. Trên toàn bộ dữ liệu có đúng 245 hộp như vậy, và **không có hộp nào v2 khớp mà v1 không khớp**.

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Mất | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| **Class 5** | cột `cls` của nhãn = 5 | 84,5% (441/522) | **44,3% (231/522)** | **210** | Tụt 40,2 điểm %, gánh 210/245 (85,7%) số hộp mất. Đây là lát làm đổi bức tranh |
| Class 1 | cls = 1 | 82,8% (3808/4597) | 82,4% (3787/4597) | 21 | Gần như không đổi |
| Class 2 | cls = 2 | 91,0% (202/222) | 91,0% (202/222) | 0 | Không đổi |
| Class 3 | cls = 3 | 80,6% (125/155) | 80,6% (125/155) | 0 | Không đổi, mẫu 155 |
| Class 4 | cls = 4 | 83,9% (1107/1320) | 82,8% (1093/1320) | 14 | Đổi nhẹ |
| Mọi class trừ 5 | cls ≠ 5 | 83,3% (5242/6294) | 82,7% (5207/6294) | 35 | Chỉ −0,6 điểm %. Nếu class 5 giữ như v1 thì v2 đạt 82,9% (5648/6816), chỉ kém v1 0,5 điểm % |
| Khoảng cách 0–10 m | khoảng cách BEV tâm hộp nhãn → xe ego | 92,3% (492/533) | 91,2% (486/533) | 6 | Gần như không đổi |
| 10–20 m | như trên | 89,2% (1044/1171) | 80,8% (946/1171) | 98 | Tụt 8,4 điểm % |
| 20–40 m | như trên | 84,0% (2234/2660) | 79,0% (2101/2660) | 133 | Tụt 5,0 điểm % |
| 40–80 m | như trên | 78,2% (1903/2434) | 77,9% (1895/2434) | 8 | Gần như không đổi |
| ≥ 80 m | như trên | 55,6% (10/18) | 55,6% (10/18) | 0 | Ít mẫu (18) |
| 0 điểm LiDAR | `n_points`=0, `src=label` trong `support.csv` | 7,1% (46/649) | 6,9% (45/649) | 1 | Thấp ở cả hai bản, v2 không làm xấu thêm |
| 1–7 điểm | như trên | 11,3% (27/239) | 10,9% (26/239) | 1 | Như trên |
| **< 8 điểm LiDAR** | `n_points` < 8 | 8,2% (73/888) | 8,0% (71/888) | 2 | 888 hộp (13,0% tổng), gần như không khớp ở cả hai bản |
| 8–29 điểm | như trên | 92,8% (1637/1764) | 89,3% (1576/1764) | 61 | |
| 30–99 điểm | như trên | 93,2% (1615/1732) | 86,1% (1492/1732) | 123 | Tụt 7,1 điểm % |
| ≥ 100 điểm | như trên | 97,0% (2358/2432) | 94,5% (2299/2432) | 59 | |
| Đầu sequence | frame 0–19 | 88,0% (2427/2758) | 83,8% (2310/2758) | 117 | |
| Giữa sequence | frame 20–39 | 83,2% (1808/2174) | 79,2% (1722/2174) | 86 | |
| Cuối sequence | frame 40–59 | 76,9% (1448/1884) | 74,6% (1406/1884) | 42 | Recall thấp nhất ở cả hai bản |
| **Gần khoảng đứt** | frame g−2 … g+1 quanh mỗi khoảng đứt g trong `ego.json` (cùng cửa sổ `near_gap` của evalkit); chỉ sequence 02–05 vì sequence_01 không có khoảng đứt | 89,9% (968/1077) | 85,7% (923/1077) | 45 | Recall gần đứt **không thấp hơn** nơi khác |
| Xa khoảng đứt (sequence 02–05) | các frame còn lại của sequence 02–05 | 80,5% (3284/4077) | 77,6% (3165/4077) | 119 | |
| sequence_03 gần đứt | frame 3–6, 19–22 | 82,9% (218/263) | 76,0% (200/263) | 18 | Tụt 6,8 điểm % |
| sequence_04 gần đứt | quanh g = 4, 7 | 89,9% (161/179) | 82,7% (148/179) | 13 | Tụt 7,3 điểm %. Mẫu nhỏ (179) |

Khoảng đứt (chỉ số frame k có `ego.T[k]` = null): sequence_02: 28, 49, 52; sequence_03: 5, 21; sequence_04: 4, 7; sequence_05: 3, 20, 26, 29, 36; sequence_01: không có.

Theo sequence (v1 → v2): sequence_01 86,1% → 81,2% (−4,9); sequence_02 91,5% → 86,3% (−5,2); sequence_03 75,2% → 71,4% (−3,8); sequence_04 78,1% → 75,3% (−2,7); sequence_05 85,8% → 84,2% (−1,7).

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

**Class 5**: 84,5% → 44,3% (441 → 231 hộp khớp, −210). Ngoài class 5, recall gần như không đổi (83,3% → 82,7%). Sụt giảm có mặt ở cả 5 sequence (class 5: 87,4→39,1; 88,9→41,7; 74,5→36,2; 80,8→38,4; 87,5→67,7 cho sequence_01…05), nên không phải hiện tượng riêng của một sequence.

Trong class 5, mức tụt phụ thuộc cự ly và số điểm:

| Lát con (chỉ class 5) | Recall v1 (a/b) | Recall v2 (a/b) |
| --- | --- | --- |
| 0–10 m | 92,9% (13/14) — ít mẫu | 92,9% (13/14) — ít mẫu |
| 10–20 m | 91,5% (108/118) | **18,6% (22/118)** |
| 20–40 m | 89,7% (217/242) | **38,4% (93/242)** |
| ≥ 40 m | 69,6% (103/148) | 69,6% (103/148) |
| 30–99 điểm | 95,6% (153/160) | **22,5% (36/160)** |
| ≥ 100 điểm | 96,8% (60/62) | **33,9% (21/62)** |
| < 8 điểm | 12,5% (8/64) | 9,4% (6/64) |

Nghĩa là v2 mất class 5 ở cự ly 10–40 m, hộp có nhiều điểm LiDAR (đủ dữ liệu để phát hiện), còn ở cự ly rất gần (0–10 m, chỉ 14 hộp), rất xa (≥ 40 m) hoặc ít điểm thì không đổi. Mức tụt 10–20 m (−8,4 điểm %) và 30–99 điểm (−7,1 điểm %) ở bảng trên về cơ bản chính là class 5. 63 trong 190 track class 5 không còn khớp frame nào ở v2 (172 track có ≥ 1 khớp ở v1). Track có nhiều mất nhất: sequence_01 track 1369 (v1 11/13 → v2 0/13), 1347 (14/16 → 6/16), sequence_02 track 1169 (5/8 → 0/8).

Giả thuyết (chưa kết luận): đây là dấu hiệu hồi quy của mô hình ở class 5 (MDL), vì vật đủ điểm, nằm ở cự ly trung bình, và v1 phát hiện được. Cần kiểm ở T4: (a) kích thước và hướng nhãn class 5 có ổn định không (nhãn nhảy thì là LBL), (b) v2 có dự đoán một hộp gần đó nhưng IoU < 0,3 (lệch kích thước, hướng) hay không dự đoán gì cả. Lưu ý: tên class (nhóm bạn đọc là 5 = Cyclist, 2 = Truck, 3 = Bus) lấy từ hướng dẫn cuboid Ngày 24, không có trong gói dữ liệu; nếu đúng thì class 5 không phải xe lớn, và nhận định "ổn định hơn ở xe lớn" của đội mô hình không bị bác bởi lát này (Truck 91,0% → 91,0%, Bus 80,6% → 80,6%) nhưng recall tổng vẫn giảm do class 5.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

1. **Hộp nhãn có < 8 điểm LiDAR**: 8,2% (73/888) ở v1 và 8,0% (71/888) ở v2; gồm 649 hộp có 0 điểm (7,1% → 6,9%). Hai bản gần như y hệt nhau (chỉ mất 2 hộp), nên không phải lỗi của v2. Trong 649 hộp 0 điểm, khoảng cách trung vị là 34,4 m, gần bằng hộp ≥ 8 điểm (32,4 m), và 263 hộp nằm trong 30 m. Vậy không thể giải thích bằng "vật ở xa nên thưa điểm"; nhiều khả năng đây là hộp nhãn không có vật thật (LBL: nhãn rỗng hoặc lệch vị trí) hoặc vật bị che. Class 1 chiếm 492/649 hộp 0 điểm. Cần phân biệt ở T4 bằng khoảng cách, tốc độ track, và việc điểm có xuất hiện ở frame lân cận.
2. **sequence_03**: recall thấp nhất ở cả hai bản (75,2% → 71,4%) và precision chỉ 86,4% / 85,1% (các sequence khác 97,5–100%). Có tới 286/1155 hộp nhãn trượt ở cả hai bản. Khả năng là vấn đề dữ liệu hoặc nhãn; cần xem episode của sequence_03 trước khi quy cho mô hình.
3. **Cuối sequence** (frame 40–59): 76,9% / 74,6%, thấp hơn đầu (88,0% / 83,8%) ở cả hai bản; số hộp trượt ở cả hai bản tăng từ 331 (đầu) lên 436 (cuối). Chưa rõ nguyên nhân; có thể là cự ly xa hơn hoặc vật bị che, cần kiểm bằng số điểm theo frame.
4. **40–80 m**: 78,2% / 77,9%, 531 hộp trượt cả hai bản.

## Phân tích theo thời gian

- **Khoảng đứt không giải thích được phần giảm recall.** Trong sequence 02–05, vùng gần khoảng đứt chiếm 1077/5154 = 20,9% hộp nhãn và 45/164 = 27,4% số hộp mất (v1 khớp, v2 không). Có nhỉnh hơn tỉ lệ hộp một chút (đặc biệt sequence_03: −6,8 điểm %, sequence_04: −7,3 điểm %), nhưng recall của chính vùng gần đứt vẫn cao hơn vùng xa (89,9% so với 80,5% ở v1). Khác biệt này một phần do khác sequence (sequence_02, 05 có recall cao). Chênh lệch nhỏ và mẫu nhỏ, nên hiện chưa đủ để kết luận PRC. Để chốt PRC hay không còn phải so số track lỗi cùng lúc trong 2 frame quanh khoảng đứt với các frame khác (chưa đo ở bước này, làm ở T4).
- **Mất tập trung theo cụm frame nhưng không bám khoảng đứt.** Số hộp mất theo nhóm 10 frame: sequence_01 [15, 8, 28, 3, 15, 12]; sequence_02 [10, 23, 10, 4, 9, 0]; sequence_03 [5, 22, 9, 6, 0, 2]; sequence_04 [22, 0, 12, 2, 0, 3]; sequence_05 [5, 7, 12, 0, 0, 1]. Các cụm lớn nhất: sequence_01 frame 20–29 (28 hộp, đỉnh ở frame 25: 5 hộp), sequence_02 frame 10–19 (23, đỉnh ở frame 9–11), sequence_03 frame 17–21 (23 hộp trong 5 frame, mỗi frame mất 3–6 hộp, sát khoảng đứt ở frame 21), sequence_04 frame 0–9 (22; frame 0–3 mất 4–6 hộp mỗi frame, sát khoảng đứt ở frame 4 và 7). Trong 4 cụm này chỉ sequence_03 và sequence_04 nằm sát khoảng đứt; sequence_01 không có khoảng đứt nào, và frame 9–11 của sequence_02 cách khoảng đứt (28) rất xa. Phần lớn các hộp mất trong mỗi cụm là class 5 (class 5 chiếm 73/81, 51/56, 36/44, 31/39, 19/25 số hộp mất theo sequence_01…05), nên các cụm này chủ yếu là các track class 5 mất cùng lúc.
- **Nếu chỉ có 3 con số cho báo cáo:** (1) class 5: 84,5% → 44,3%, chiếm 210/245 hộp mất; (2) 888 hộp nhãn < 8 điểm có recall ~8% ở cả hai bản (không liên quan v2); (3) vùng gần khoảng đứt không có recall thấp hơn (89,9% so với 80,5%).

## Ghi chú cho báo cáo: recall có trọng số theo class

Cùng một bộ trọng số và cùng cách khớp cho v1 và v2; trọng số = 2 cho class 4–5, = 1 cho class còn lại (lý do: class 4–5 giả định là nhóm có rủi ro cao hơn).

| Bộ trọng số | Recall v1 (tử/mẫu có trọng số) | Recall v2 (tử/mẫu có trọng số) | Chênh lệch |
| --- | --- | --- | --- |
| Không trọng số (thường) | 83,38% (5683/6816) | 79,78% (5438/6816) | −3,59 điểm % |
| **Class 4–5 = 2, còn lại = 1** | **83,52% (7231/8658)** | **78,10% (6762/8658)** | **−5,42 điểm %** |
| Class 5 = 2, còn lại = 1 (đối chiếu) | 83,46% (6124/7338) | 77,26% (5669/7338) | −6,20 điểm % |
| Class 4–5 = 3, còn lại = 1 (đối chiếu) | 83,61% (8779/10500) | 77,01% (8086/10500) | −6,60 điểm % |

Khi tăng trọng số cho xe lớn thì mức giảm của v2 nặng hơn (−3,59 → −5,42 điểm %). Kết luận "v2 giảm nhẹ" chỉ đúng với recall thường. IDSW báo riêng: v1 49, v2 94 (+45; với `--consecutive-idsw`: 27 → 51).
