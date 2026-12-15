# Báo cáo tổng hợp nhóm · Day 28 — BlueTeam (Mã nhóm `024`)

Một trang. Chỉ ghi số tổng hợp.

## Kết luận ngắn

Recall gộp giảm từ 83,4% (v1) xuống 79,8% (v2); 210/245 hộp bị mất thuộc class Pedestrian, nên phần lớn mức giảm nghiêng về lỗi mô hình. Đề xuất **Rework** v2; bộ nhãn cũng cần kiểm lại vì mới sửa ở sequence_01.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = 83,4% (5683/6816), v2 = 79,8% (5438/6816), chênh −3,6 điểm phần trăm. Precision 96,8% → 95,9%.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | 26 | 40 |
| LBL | 10 | 40 |
| PRC | 4 | 40 |
| SNS | 0 | 40 |

16/40 mã là mã tạm: số đo còn khớp một giả thuyết khác (chủ yếu SNS do ít điểm), phép đo phân biệt ghi trong `evidence`.

**Thời gian và khoảng đứt:** gần khoảng đứt (frame g−2…g+1, cùng cửa sổ `near_gap` của evalkit) recall 89,9% (968/1077) → 85,7% (923/1077); các frame khác 82,2% (4715/5739) → 78,7% (4515/5739). Vùng gần khoảng đứt chiếm 15,8% hộp nhãn và 18,4% (45/245) số hộp mất: chênh nhỏ, chưa đủ để quy mức giảm cho PRC.

Các lát tạo lại được bằng `python src/cat_lat.py`.

## Căn cứ sửa nhãn

Cả 30 thao tác nằm ở sequence_01.

| Thao tác trong `fixes.csv` | Lý do | Phép đo đã kiểm |
| --- | --- | --- |
| 1–12 `delete_label` | Hộp nhãn không có điểm LiDAR đỡ | 80 hộp bị xóa, 79 hộp có 0 điểm, 1 hộp có 1 điểm |
| 13–22 `set_yaw` | Hướng lật so với trung vị track | Lệch 154–179°; hộp có 6–160 điểm. Căn cứ là tính nhất quán theo track, chưa đo hướng trực tiếp từ điểm |
| 23–30 `set_size` | Kích thước nhảy trong cùng track | 8 track, 131 hộp; tỉ lệ lớn nhất/nhỏ nhất 1,26–3,53 |

Phần chất lượng nhãn khôi phục: chờ coach trả kết quả.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL: v2 bỏ sót Pedestrian | 84,5% (441/522) → 44,3% (231/522); 210/245 hộp mất; ở 10–20 m còn 18,6% (22/118) | Đội mô hình kiểm dữ liệu huấn luyện và ngưỡng của class 5 giữa v1 và v2, sửa rồi đo lại | P0 |
| 2 | LBL: hộp nhãn không có điểm | 649 hộp 0 điểm, recall thấp ở cả hai bản (7,1% → 6,9%); sau sửa còn 558 hộp ở sequence_03–05 | Kiểm lại nhãn sequence_03–05 trên BEV trước khi dùng để đánh giá lần sau | P1 |
| 3 | Đổi ID (MDL là chính, có PRC) | IDSW 49 → 94; chỉ tính frame liền kề 27 → 51; 18 episode `id` trong mẫu: MDL 11, LBL 4, PRC 3 | Đội mô hình sửa khâu nối ID của tracker; đo riêng IDSW quanh khoảng đứt | P1 |

## Recall có trọng số theo class

Cyclist = 3, Pedestrian = 3 (người dễ bị tổn thương), Truck = 1,5, Bus = 1,5, Car = 1. Cùng bộ trọng số cho v1 và v2.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 8942,5 | 10688,5 | 83,66% |
| v2 | 8249,5 | 10688,5 | 77,18% |

Mức giảm có trọng số là −6,48 điểm phần trăm, so với −3,6 của recall thường. Thử bộ khác (class 4–5 = 2, còn lại = 1) giảm −5,42 điểm: cùng chiều. IDSW báo riêng: 49 → 94.

## Giới hạn

- Không có nhãn chuẩn. Mẫu 40/1009 episode ưu tiên một số loại lỗi và chỉ lấy từ v2, nên không cộng tuyến tính được thành phần trăm recall theo nguyên nhân.
- Mẫu không có SNS không có nghĩa là không có lỗi cảm biến: 1068 hộp dưới 10 điểm có recall khoảng 22% ở cả hai bản.
- Tên class (5 = Pedestrian…) lấy từ hướng dẫn cuboid Ngày 24, không có trong gói dữ liệu; đã đối chiếu kích thước hộp trung vị (class 4: 2,3 × 0,8 × 1,4 m; class 5: 0,8 × 0,8 × 1,7 m).

## Quyết định: Rework v2

Điều kiện kiểm định lại: recall Pedestrian ≥ 84,0% mà không làm giảm Car và Cyclist; IDSW ≤ 50; đo trên nhãn đã áp dụng `fixes.csv` và đã kiểm lại sequence_02–05. Chi tiết trong `ket-qua/decision.md`.
