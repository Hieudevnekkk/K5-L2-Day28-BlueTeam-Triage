# Báo cáo tổng hợp nhóm · Day 28 — BlueTeam (Mã nhóm `024`)

## 1. Tóm tắt phát hiện chính
1. **Tái lập chính xác số công bố (`metrics_repro.md`):** Recall gộp giảm từ `83,4%` (`5683/6816`) xuống `79,8%` (`5438/6816`, `-3,6%`); IDSW tăng từ `49` lên `94` (`+45`). Khi chỉ đếm IDSW liên tiếp (`--consecutive-idsw`), IDSW v2 giảm từ `94` xuống `51` (`43/94 = 45,7%` xảy ra sau gián đoạn).
2. **Nguyên nhân lớn nhất là lỗi mô hình v2 trên `Pedestrian` (`slices.md`):** Riêng lớp `Pedestrian` giảm từ `84,5%` (`441/522`) xuống `44,3%` (`231/522`, **`-40,2%`**), chiếm **`210/245` (`85,7%`)** tổng số TP bị mất của v2 — tập trung ở vùng gần `<40 m` có `>= 10` điểm LiDAR.
3. **Phân loại mẫu 40 episode (`sample40.json`, `triage.json`):** Trong 40 episode mẫu cố định theo mã `024`: **`MDL`: 26 (65,0%)**, **`LBL`: 10 (25,0%)**, **`PRC`: 4 (10,0%)**, **`SNS`: 0 (0,0%)** *(lưu ý: trong toàn bộ 6816 GT vẫn có 1068 hộp `<10` điểm với Recall `21,9%` phản ánh giới hạn `SNS`/`LBL` nền)*. `16/40` mã là mã tạm: số đo vẫn còn khớp một giả thuyết khác (chủ yếu `SNS` do ít điểm), đã ghi phép đo phân biệt trong `evidence`.
4. **Sửa nhãn trung thực (`fixes.csv`, tag `fixes-d28`):** Thực hiện đúng **30 thao tác** dựa trên bằng chứng LiDAR (không sửa theo dự đoán v2): `12` lệnh `delete_label` (hộp nhãn `0` điểm LiDAR liên tiếp ≥ 4 frame), `10` lệnh `set_yaw` (nhãn lật ngược > 135° so với trung vị track), `8` lệnh `set_size` (nhãn nhảy kích thước > 25% giữa các frame).

## 2. Recall có trọng số theo Class (An toàn VRU)
- **Bộ trọng số chọn (giữ cố định cho cả v1 và v2):** `Cyclist = 3,0`, `Pedestrian = 3,0` (nhóm người dễ tổn thương — VRU), `Truck = 1,5`, `Bus = 1,5` (xe cỡ lớn rủi ro va chạm cao), `Car = 1,0` (mốc chuẩn).
- **Tử số & mẫu số có trọng số:**
  - **v1:** `8942.5 / 10688.5` = **`83.66%`** (so với Recall thường `83,4%`)
  - **v2:** `8249.5 / 10688.5` = **`77.18%`** (so với Recall thường `79,8%`)
  - **Mức suy giảm có trọng số:** **`-6.48%`** (nặng hơn gần gấp đôi mức giảm `-3,6%` của Recall thường vì trọng số cao đặt vào `Pedestrian`).
- **IDSW (báo tách riêng):** v1 = `49` → v2 = `94` (`+91,8%`; `51` ca liên tiếp và `43` ca sau gián đoạn).

## 3. Giới hạn khi quy phần suy giảm Recall & Khuyến nghị
- **Giới hạn:** Không có nhãn chuẩn tuyệt đối (Gold) trong `student_pack`; tỷ lệ `MDL/LBL/PRC` suy ra từ mẫu `40/1009` episode không thể cộng tuyến tính để quy chính xác 100% từng phần trăm suy giảm Recall mà chỉ dùng để xếp hạng ưu tiên xử lý.
- **Quyết định (`ket-qua/decision.md`):** **`Rework` (Không phát hành v2)**. Yêu cầu đội mô hình khắc phục hồi quy `Pedestrian` (`44,3% → >= 84%`) và tối ưu liên kết tracker qua gián đoạn (`IDSW <= 50`), đồng thời cập nhật bộ nhãn sạch sau `fixes.csv` trước khi kiểm định lại.
