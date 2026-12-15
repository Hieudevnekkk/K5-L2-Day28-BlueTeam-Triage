# Quyết định phát hành mô hình v2 · Nhóm 024 (`decision.md`)

- **Quyết định cuối cùng:** **`Rework` (Từ chối phát hành v2; giữ v1 chạy sản xuất)**

## Căn cứ định lượng
1. **Hồi quy nghiêm trọng trên đối tượng dễ tổn thương (`Pedestrian`):** Recall `Pedestrian` tụt `-40,2%` (`441/522 = 84,5%` → `231/522 = 44,3%`), kéo Recall có trọng số an toàn giảm `-6,48` điểm phần trăm (`83,66% → 77,18%`). Suy giảm xảy ra ngay ở vùng gần `< 20 m` (`-6,1%`) và vật đủ điểm `>= 50 pts` (`-3,8%`).
2. **Độ ổn định tracking xấu đi rõ rệt:** `IDSW` tăng từ `49` lên `94` (`+91,8%`), trong đó `51` ca đổi ID trực tiếp ở frame liên tiếp và `43` ca sau gián đoạn.
3. **Tỷ trọng lỗi mô hình áp đảo trong mẫu 40 episode:** `26/40` (`65,0%`) episode thuộc nguyên nhân gốc `MDL`, so với `10/40` (`25,0%`) `LBL` và `4/40` (`10,0%`) `PRC`.

## Điều kiện mở lại (Re-evaluation Gate)
1. Đội mô hình sửa hồi quy lớp `Pedestrian` đạt Recall `>= 84,0%` (không giảm `Car`/`Cyclist`).
2. Giảm `IDSW` tổng xuống `<= 50` (đặc biệt cải thiện khả năng giữ ID qua khoảng che khuất/đứt ngắn).
3. Chạy lại đánh giá trên tập nhãn đã áp dụng 30 phép sửa trung thực trong `ket-qua/fixes.csv` và kiểm định trên tập holdout độc lập.

## Quyết định theo đối tượng

Release = đủ tốt để dùng tiếp; Hold = chưa đủ bằng chứng, nêu phép đo cần làm; Rework = lỗi đã xác nhận, nêu phần phải làm lại và ai làm.

| Đối tượng | Quyết định | Lý do (kèm số liệu) | Điều kiện / việc cần làm |
| --- | --- | --- | --- |
| Mô hình v2 | **Rework** | Recall 83,4% → 79,8%; Pedestrian 84,5% → 44,3%; IDSW 49 → 94 | Đội mô hình đạt các điều kiện kiểm định lại ở trên |
| Bộ nhãn sequence_01 | **Rework** | 30 thao tác sửa (12 xóa, 10 hướng, 8 kích thước); còn 12 hộp 0 điểm | P3 áp dụng `fixes.csv`, kiểm 12 hộp còn lại, đo lại |
| Bộ nhãn sequence_02 | **Hold** | 1 hộp 0 điểm; chưa có thao tác sửa, chưa soát hướng và kích thước | Soát tính nhất quán hướng, kích thước theo track |
| Bộ nhãn sequence_03 | **Hold** | 211/1155 hộp 0 điểm; FP v2 = 144; chưa sửa | Xem BEV để tách hộp thừa, hộp lệch và vật bị che |
| Bộ nhãn sequence_04 | **Hold** | 232/1422 hộp 0 điểm; chưa sửa | Như trên |
| Bộ nhãn sequence_05 | **Hold** | 114/1498 hộp 0 điểm; chưa sửa | Như trên |
