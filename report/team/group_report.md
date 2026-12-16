# Báo cáo tổng hợp nhóm · Day 28 — BlueTeam (Mã nhóm `024`)

## Kết luận

**Rework v2.** Sau khi sửa nhãn, v2 vẫn khớp ít hơn v1 245 hộp trên 6.736 hộp nhãn. Riêng người đi bộ chiếm 210/245 (85,7%) mức giảm ròng. Recall lớp này giữ nguyên sau sửa ở cả v1 (441/522) và v2 (231/522).

## Phân loại trên nhãn gốc

Trong 40 episode của v2, nhóm gán MDL 26/40, LBL 10/40, PRC 4/40 và SNS 0/40. Có 16/40 kết luận tạm thời vì còn giả thuyết khác, chủ yếu là SNS do ít điểm. Nhóm ghi phép đo phân biệt trong `evidence`.

**Thời gian và khoảng đứt:** gần khoảng đứt (frame g−2…g+1, cùng cửa sổ `near_gap` của evalkit) recall 89,9% (968/1077) → 85,7% (923/1077); các frame khác 82,2% (4715/5739) → 78,7% (4515/5739). Vùng gần khoảng đứt chiếm 15,8% hộp nhãn và 18,4% (45/245) số hộp mất: chênh nhỏ, chưa đủ để quy mức giảm cho PRC.

Các lát tạo lại được bằng `python src/cat_lat.py`.

## Căn cứ sửa nhãn

Cả 30 thao tác nằm ở sequence_01.

| Thao tác trong `fixes.csv` | Lý do | Phép đo đã kiểm |
| --- | --- | --- |
| 1–12 `delete_label` | Hộp nhãn không có điểm LiDAR đỡ | 80 hộp bị xóa, 79 hộp có 0 điểm, 1 hộp có 1 điểm |
| 13–22 `set_yaw` | Hướng lật so với trung vị track | Lệch 154–179°; hộp có 6–160 điểm. Căn cứ là tính nhất quán theo track, chưa đo hướng trực tiếp từ điểm |
| 23–30 `set_size` | Kích thước nhảy trong cùng track | 8 track, 131 hộp; tỉ lệ lớn nhất/nhỏ nhất 1,26–3,53 |

## Kết quả gộp 5 sequence trước và sau sửa

Nhóm áp dụng [30 thao tác](../../ket-qua/fixes.csv) theo thứ tự trên bản sao nhãn, giữ nguyên dự đoán và ghép lại bằng `evalkit` ở ngưỡng IoU BEV 0,3.

| Chỉ số | v1 gốc | v1 sau sửa | v2 gốc | v2 sau sửa |
| --- | ---: | ---: | ---: | ---: |
| Recall | 83,38% (5683/6816) | 84,32% (5680/6736) | 79,78% (5438/6816) | 80,69% (5435/6736) |
| Precision | 96,83% (5683/5869) | 96,78% (5680/5869) | 95,86% (5438/5673) | 95,80% (5435/5673) |
| FN / FP | 1133 / 186 | 1056 / 189 | 1378 / 235 | 1301 / 238 |
| IDSW / Frag | 49 / 207 | 48 / 205 | 94 / 225 | 93 / 223 |

**Recall tăng do mẫu số giảm.** Với mỗi phiên bản, 80 hộp bị xóa gồm 78 hộp bỏ sót và 2 hộp đã khớp. Chỉnh hướng giữ nguyên số hộp khớp, chỉnh kích thước làm mất thêm 1 hộp khớp. Recall v1 tăng 0,95 điểm phần trăm và v2 tăng 0,90 điểm, tính trước khi làm tròn. Chất lượng nhãn khôi phục vẫn cần coach đánh giá riêng.

## Phát hiện trên nhãn gốc

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL: v2 bỏ sót Pedestrian | 84,5% (441/522) → 44,3% (231/522); 210/245 hộp mất; ở 10–20 m còn 18,6% (22/118) | Đội mô hình kiểm dữ liệu huấn luyện và ngưỡng của class 5 giữa v1 và v2, sửa rồi đo lại | P0 |
| 2 | LBL: hộp nhãn không có điểm | 649 hộp 0 điểm, recall thấp ở cả hai bản (7,1% → 6,9%); 558 hộp thuộc sequence_03–05 chưa sửa | Kiểm lại nhãn sequence_03–05 trên BEV trước khi dùng để đánh giá lần sau | P1 |
| 3 | Đổi ID (MDL là chính, có PRC) | IDSW 49 → 94; chỉ tính frame liền kề 27 → 51; 18 episode `id` trong mẫu: MDL 11, LBL 4, PRC 3 | Đội mô hình sửa khâu nối ID của tracker; đo riêng IDSW quanh khoảng đứt | P1 |

## Recall có trọng số theo class

Cyclist = 3, Pedestrian = 3 (người dễ bị tổn thương), Truck = 1,5, Bus = 1,5, Car = 1. Cùng bộ trọng số cho v1 và v2.

| Nhãn | Recall có trọng số v1 | Recall có trọng số v2 | Chênh lệch v2 − v1 |
| --- | ---: | ---: | ---: |
| Gốc | 83,66% (8942,5/10688,5) | 77,18% (8249,5/10688,5) | −6,48 điểm phần trăm |
| Sau sửa | 84,50% (8935,5/10574,5) | 77,95% (8242,5/10574,5) | −6,55 điểm phần trăm |

Sau sửa, recall thường giảm 3,64 điểm phần trăm từ v1 sang v2. Khi thử trọng số 2 cho class 4–5 và 1 cho các lớp còn lại trên nhãn gốc, recall giảm 5,42 điểm phần trăm.

## Giới hạn

- Không có nhãn chuẩn. Mẫu 40/1009 episode ưu tiên một số loại lỗi và chỉ lấy từ v2, nên không cộng tuyến tính được thành phần trăm recall theo nguyên nhân.
- Mẫu không có SNS không có nghĩa là không có lỗi cảm biến: 1068 hộp dưới 10 điểm có recall khoảng 22% ở cả hai bản.
- Tên class (5 = Pedestrian…) lấy từ hướng dẫn cuboid Ngày 24, không có trong gói dữ liệu; đã đối chiếu kích thước hộp trung vị (class 4: 2,3 × 0,8 × 1,4 m; class 5: 0,8 × 0,8 × 1,7 m).

## Quyết định: Rework v2

Sau sửa, v2 vẫn chưa đạt hai ngưỡng phát hành. Recall Pedestrian là 44,3% (yêu cầu ≥ 84,0%) và IDSW là 93 (yêu cầu ≤ 50). Đội mô hình cần khắc phục cả hai mà không giảm recall Car và Cyclist. Nhóm đánh giá cần rà soát thêm sequence_02–05 trước khi [kiểm định lại](../../ket-qua/decision.md).
