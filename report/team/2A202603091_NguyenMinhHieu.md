# Báo cáo cá nhân · Day 28 — Nguyễn Minh Hiếu (2A202603091)

- **Nhóm** BlueTeam (mã nhóm `024`, lớp `K5-L2`)
- **Vai trò** P3 · Trưởng sửa nhãn

## Việc đã thực hiện

- **T1–T4** · Rà soát 1.009 episode của v2 trên 5 sequence. Trên [trình xem BEV](../../error_triage.html), ưu tiên kiểm tra 24 trường hợp v1 và v2 cùng lệch so với nhãn trong nhiều frame.
- **T5** · Lập [`fixes.csv`](../../ket-qua/fixes.csv), đối chiếu số điểm LiDAR trong hộp, hướng và kích thước của cùng một vật qua các frame liền kề. Với các trường hợp nghi lật hướng, kiểm tra thêm quỹ đạo sau khi bù chuyển động của xe thu.

## Kiểm chứng và điều đã học

Đối chiếu track và khoảng frame của từng thao tác với dữ liệu nhãn và số điểm LiDAR trong `support.csv`. Kết quả khớp với phần [Căn cứ sửa nhãn](group_report.md#căn-cứ-sửa-nhãn) của báo cáo nhóm. Cả **30 thao tác** đều thuộc `sequence_01`.

| Thao tác | Số thao tác | Kết quả kiểm tra |
| --- | ---: | --- |
| Xóa nhãn (`delete_label`) | 12 | Trong 80 hộp được chọn để xóa, 79 hộp có 0 điểm LiDAR và 1 hộp có 1 điểm. |
| Sửa hướng (`set_yaw`) | 10 | Góc yaw của 10 hộp lệch 154–179° so với trung vị của track. |
| Sửa kích thước (`set_size`) | 8 | Thay đổi kích thước trên 8 track, ảnh hưởng đến 131 hộp. |

Hộp xoay 180° vẫn bao quanh cùng một cụm điểm LiDAR. Khi kiểm tra lỗi lật hướng, cần đối chiếu góc yaw với quỹ đạo qua nhiều frame và xét cả khả năng xe đang lùi. Nhóm chưa có nhãn chuẩn để đo mức cải thiện sau khi sửa.

## Exit ticket (3 câu)

1. **Phân biệt lỗi nhãn và lỗi mô hình trong một episode `miss` bằng cách nào?**
   So sánh số điểm LiDAR trong hộp qua các frame liền kề. Nếu cụm điểm vẫn rõ, nằm trong hộp và v1 phát hiện được vật nhưng v2 bỏ sót, bằng chứng nghiêng về lỗi mô hình. Nếu cụm điểm di chuyển ra ngoài hộp trong khi nhãn đứng yên, cần kiểm tra lại vị trí nhãn.
2. **Vì sao cần đếm theo episode bên cạnh số frame lỗi?**
   Trong [mẫu 40 episode](../../ket-qua/sample40.json), lỗi đổi ID xảy ra nhiều đợt hơn lỗi bỏ sót (18 so với 13 episode). Khi cộng số frame lỗi của từng episode, lỗi bỏ sót lại chiếm 73 lượt, còn đổi ID chỉ có 19 lượt. Cách đếm theo episode tránh việc một đợt lỗi kéo dài được tính thành nhiều sự cố riêng biệt.
3. **Kết luận nào cần kiểm chứng thêm?**
   Chưa đủ căn cứ để kết luận cả 80 hộp được chọn để xóa đều là nhãn thừa. Cần kiểm tra xem vật có tiếp tục theo quỹ đạo cũ sau đoạn mất điểm hay không. Nếu nhiều vật ở cùng khoảng cách đồng thời mất điểm, cần kiểm tra thêm dữ liệu cảm biến tại vùng đó.
