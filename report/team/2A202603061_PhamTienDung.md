# Báo cáo cá nhân · Day 28 — Phạm Tiến Dũng (2A202603061)

- **Nhóm:** BlueTeam (Mã nhóm `024`, lớp `K5-L2`)
- **Vai trò:** P4 · Trưởng báo cáo

## Việc đã thực hiện

- Chặng chuẩn bị: đặt `student_pack` vào repo và kiểm gói bằng `check_setup.py` (kết quả “Sẵn sàng.”).
- Chặng báo cáo (T6): bổ sung `report/team/group_report.md` (phát hiện, căn cứ sửa nhãn, khoảng đứt), `ket-qua/decision.md` (quyết định cho từng bộ nhãn) và cập nhật `ket-qua/present.pdf`.
- Script cắt lát: `src/cat_lat.py`, tính recall v1/v2 theo class, khoảng cách, số điểm LiDAR, frame, khoảng đứt và recall có trọng số.
- Công cụ AI (Claude Code): hỗ trợ viết script, soạn các tệp trên và chạy các phép kiểm tổng hợp.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** recall gộp đo lại khớp số công bố, v1 83,4% (5683/6816) và v2 79,8% (5438/6816); cả 30 thao tác sửa nhãn đều nằm ở sequence_01.
- **Cách kiểm:** chạy lại `evalkit` và đếm tổng hợp trên `fixes.csv`.
- **Điều đã học:** phải ghi rõ cách đếm trước khi so hai số. IDSW v1 = 49 (mọi lần đổi) không so được với v2 = 51 (chỉ frame liền kề); cùng cách đếm là 49 → 94 hoặc 27 → 51.

## Exit ticket (3 câu)

1. **Vì sao không nên kết luận ngay v2 tệ hơn chỉ từ Recall gộp giảm `83,4% → 79,8%`?**
   Vì Recall gộp che giấu nguyên nhân thật: phải cắt lát theo class, khoảng cách, số điểm LiDAR và khoảng đứt dữ liệu mới tách được lỗi mô hình (`MDL`: `Pedestrian` tụt `-40,2%`) khỏi lỗi nhãn (`LBL`: hộp `0` điểm, lật yaw, nhảy kích thước) và lỗi quy trình (`PRC`: khoảng đứt `13,5 s`).
2. **Tại sao sửa nhãn trong `fixes.csv` không được sửa theo dự đoán của mô hình v2?**
   Sửa nhãn cho khớp dự đoán v2 sẽ làm méo tập kiểm định (data leakage ngược), biến lỗi của mô hình thành "đúng" và làm mất tính khách quan của đánh giá. Mọi thao tác trong `fixes.csv` phải chỉ dựa trên bằng chứng cảm biến/hình học LiDAR độc lập.
3. **Khi nào nên báo Recall có trọng số theo class và tại sao vẫn phải báo IDSW riêng?**
   Cần dùng Recall có trọng số khi các lớp có mức độ rủi ro an toàn khác nhau (ví dụ `Cyclist` và `Pedestrian` trọng số `3,0` cao hơn `Car` `1,0`, khiến mức giảm v2 lộ rõ là `-6,48` điểm phần trăm thay vì `-3,6%`). IDSW phải báo riêng vì nó đo độ ổn định tracking theo thời gian, không thể gộp chung vào tỷ lệ phát hiện từng frame.
