# Báo cáo cá nhân · Day 28 — Dương Quang Chung (2A202603217)

- **Nhóm:** BlueTeam (Mã nhóm `024`, lớp `K5-L2`)
- **Vai trò:** P3 · Trưởng sửa nhãn
- **Đóng góp chính:** Lọc các lỗi nhãn `LBL` có bằng chứng LiDAR (`0` điểm, lật yaw `>135°`, nhảy kích thước `>25%`) lập `fixes.csv` (30 thao tác) và xây tool nâng cao `src/tinh-nang/auto_triage_audit.py`.
- **Bài học rút ra:** Tách lỗi theo episode và cắt lát theo class/khoảng cách/điểm LiDAR giúp phát hiện ngay điểm mù hồi quy `-40,2%` trên `Pedestrian` mà con số gộp `79,8%` không thể hiện rõ; đồng thời luôn phải giữ ranh giới nghiêm ngặt giữa bằng chứng LiDAR và dự đoán mô hình khi sửa nhãn.

## Exit ticket (3 câu)

1. **Vì sao không nên kết luận ngay v2 tệ hơn chỉ từ Recall gộp giảm `83,4% → 79,8%`?**
   Vì Recall gộp che giấu nguyên nhân thật: phải cắt lát theo class, khoảng cách, số điểm LiDAR và khoảng đứt dữ liệu mới tách được lỗi mô hình (`MDL`: `Pedestrian` tụt `-40,2%`) khỏi lỗi nhãn (`LBL`: hộp `0` điểm, lật yaw, nhảy kích thước) và lỗi quy trình (`PRC`: khoảng đứt `13,5 s`).
2. **Tại sao sửa nhãn trong `fixes.csv` không được sửa theo dự đoán của mô hình v2?**
   Sửa nhãn cho khớp dự đoán v2 sẽ làm méo tập kiểm định (data leakage ngược), biến lỗi của mô hình thành "đúng" và làm mất tính khách quan của đánh giá. Mọi thao tác trong `fixes.csv` phải chỉ dựa trên bằng chứng cảm biến/hình học LiDAR độc lập.
3. **Khi nào nên báo Recall có trọng số theo class và tại sao vẫn phải báo IDSW riêng?**
   Cần dùng Recall có trọng số khi các lớp có mức độ rủi ro an toàn khác nhau (ví dụ `Cyclist` và `Pedestrian` trọng số `3,0` cao hơn `Car` `1,0`, khiến mức giảm v2 lộ rõ là `-6,48%` thay vì `-3,6%`). IDSW phải báo riêng vì nó đo độ ổn định tracking theo thời gian, không thể gộp chung vào tỷ lệ phát hiện từng frame.
