# Báo cáo cá nhân · Day 28

**Dương Quang Chung · MSSV 2A202603217**<br>
Lớp K5-L2 · BlueTeam · Mã nhóm `024` · P3 – Trưởng sửa nhãn

## Việc đã thực hiện

| Chặng | Phần việc của em | Kết quả |
| --- | --- | --- |
| T4 – Phân loại lỗi | Rà soát các trường hợp nghi lỗi nhãn (`LBL`) trong mẫu 40 episode. Đối chiếu số điểm LiDAR trong hộp với độ ổn định của hướng và kích thước trên cùng track. | [Kết quả phân loại](../../ket-qua/triage.json) |
| T5 – Sửa nhãn | Lập danh sách 30 thao tác cho `sequence_01`, gồm 12 lần xóa nhãn, 10 lần chỉnh hướng và 8 lần chỉnh kích thước. | [Danh sách thao tác](../../ket-qua/fixes.csv) |
| T4–T5 – Hỗ trợ rà soát | Xây dựng công cụ quét 5 sequence để tìm các track cần kiểm tra, đếm khoảng đứt dữ liệu và so sánh recall lớp người đi bộ giữa v1 và v2. | [Mã nguồn công cụ](../../src/tinh-nang/auto_triage_audit.py) |

Công cụ đánh dấu track có ít nhất 4 frame không có điểm LiDAR trong hộp. Với track có từ 4 quan sát, công cụ kiểm tra góc lệch so với hướng trung vị có vượt 135° hay không. Với track có từ 5 quan sát, công cụ kiểm tra tỉ số lớn nhất trên nhỏ nhất của chiều dài hoặc chiều rộng có vượt 1,25 hay không. Em dùng các dấu hiệu này để chọn trường hợp cần xem lại. Riêng việc hộp có 0 điểm chưa đủ để quyết định xóa vì vật thể có thể bị che khuất.

## Kiểm chứng và điều đã học

**Kiểm tra danh sách sửa nhãn.** Em nhóm các dòng trong `fixes.csv` theo sequence và loại thao tác bằng PowerShell.

```powershell
Import-Csv ket-qua/fixes.csv | Group-Object seq,op | Select-Object Count,Name
```

Tổng số thao tác là 12 + 10 + 8 = 30, đúng giới hạn của bài. Cả 30 thao tác đều thuộc `sequence_01`. Con số này khác với 10/40 episode được nhóm gán `LBL` vì một thao tác có thể tác động đến nhiều frame và một episode có thể cần nhiều thao tác.

### Kết quả trước và sau 30 thao tác sửa nhãn

Em áp dụng lần lượt 30 dòng trong `fixes.csv` lên bản sao nhãn trong bộ nhớ. Em giữ nguyên dự đoán, ghép lại hộp bằng `evalkit.match_all` với ngưỡng IoU BEV 0,3 và cộng các số đếm của 5 sequence trước khi tính tỉ lệ. Bốn sequence còn lại giữ nguyên nhãn.

| Chỉ số gộp | v1 trước sửa | v1 sau sửa | v2 trước sửa | v2 sau sửa |
| --- | ---: | ---: | ---: | ---: |
| Recall (TP / số hộp nhãn) | 83,38% (5.683/6.816) | 84,32% (5.680/6.736) | 79,78% (5.438/6.816) | 80,69% (5.435/6.736) |
| Precision (TP / số dự đoán) | 96,83% (5.683/5.869) | 96,78% (5.680/5.869) | 95,86% (5.438/5.673) | 95,80% (5.435/5.673) |
| Bỏ sót (FN) | 1.133 | 1.056 | 1.378 | 1.301 |
| Dự đoán không khớp (FP) | 186 | 189 | 235 | 238 |
| Đổi ID (IDSW) | 49 | 48 | 94 | 93 |
| Phân mảnh (Frag) | 207 | 205 | 225 | 223 |

Riêng `sequence_01`, recall v1 tăng từ 86,10% (1.431/1.662) lên 90,27% (1.428/1.582). Recall v2 tăng từ 81,23% (1.350/1.662) lên 85,15% (1.347/1.582).

**Vì sao recall tăng dù số hộp khớp giảm?** Em đo lại sau từng nhóm thao tác và thấy cả v1 lẫn v2 có cùng mức thay đổi về số hộp khớp.

1. Sau 12 thao tác xóa theo khoảng frame, tập đánh giá giảm 80 hộp nhãn. Với mỗi phiên bản, 78 hộp trong số đó vốn bị bỏ sót và 2 hộp đã khớp.
2. Sau 10 lần chỉnh hướng, tổng TP, FP, FN, IDSW và Frag giữ nguyên so với bước 1.
3. Sau 8 lần đặt kích thước cho toàn track, 131 dòng nhãn được áp dụng kích thước mới. Mỗi phiên bản mất thêm 1 hộp khớp. Trên các nhãn còn lại, không có hộp nào chuyển từ bỏ sót sang khớp.

**Kết luận.** Recall gộp tăng 0,95 điểm phần trăm ở v1 và 0,90 điểm ở v2, tính từ các phân số trước khi làm tròn. Mẫu số giảm 80 hộp trong khi tử số giảm 3 hộp. Dự đoán được giữ nguyên, nên mức tăng này phản ánh thay đổi của tập nhãn. Chưa có nhãn chuẩn độc lập để xác nhận chất lượng của từng thao tác. Em ưu tiên rà soát lại các hộp mất khớp bằng LiDAR và các frame lân cận.

**Đối chiếu với lớp người đi bộ trên nhãn gốc.** Từ [bảng chỉ số](../../ket-qua/metrics_repro.md), số hộp khớp giảm từ 5.683 xuống 5.438 trên cùng 6.816 hộp nhãn. Đối chiếu [bảng cắt lát](../../ket-qua/slices.md), riêng lớp người đi bộ giảm từ 441/522 xuống 231/522, tương ứng 40,2 điểm phần trăm. Mức giảm ròng của lớp này chiếm 210/245 ≈ 85,7% mức giảm ròng toàn bộ tập.

Điều em rút ra là cần giữ tiêu chí sửa nhãn độc lập với dự đoán v2. Nếu dịch hộp theo dự đoán để tăng số lần khớp, em có thể che mất lỗi bỏ sót người đi bộ. Em đồng ý với [quyết định Rework](../../ket-qua/decision.md) vì sau sửa, recall người đi bộ vẫn là 441/522 ở v1 và 231/522 ở v2. Chênh lệch vẫn ở mức 40,2 điểm phần trăm và v2 còn 93 lần đổi ID, cao hơn ngưỡng 50 của nhóm.

## Exit ticket

### 1. Phép đo nào giúp phân biệt lỗi nhãn và lỗi mô hình khi cùng xuất hiện một episode miss?

Em so sánh số điểm LiDAR trong hộp ở các frame bị bỏ sót với trung vị của các frame liền trước và sau trên cùng track. Nếu số điểm vẫn ổn định, hộp bám đúng cụm điểm và chỉ v2 bỏ sót, em nghiêng về lỗi mô hình. Nếu số điểm trong hộp giảm đột ngột nhưng cụm điểm vẫn hiện rõ ngay bên cạnh, em kiểm tra khả năng nhãn bị lệch. Nếu cả cụm điểm biến mất, em cần kiểm tra che khuất hoặc gián đoạn dữ liệu trước khi sửa.

### 2. Vì sao dùng episode thay cho từng frame lỗi?

Em dùng `evalkit` tạo lại mẫu nhóm `024` từ 1.009 episode của v2. Cả 40 mã và thứ tự đều khớp với [mẫu đã nộp](../../ket-qua/sample40.json). Em nhóm theo loại lỗi và cộng trường `n_frames` của từng episode để kiểm tra lại số frame trong phần bằng chứng.

| Loại lỗi | Số episode | Tổng số frame ghi nhận trong các episode |
| --- | ---: | ---: |
| Đổi ID (`id`) | 18 | 19 |
| Bỏ sót (`miss`) | 13 | 73 |

Đếm theo episode thì đổi ID xuất hiện nhiều đợt hơn. Đếm theo frame thì bỏ sót chiếm nhiều lượt hơn vì một đợt có thể kéo dài. Em dùng episode để chọn các sự cố cần điều tra và dùng số frame để mô tả thời gian ảnh hưởng. Các frame được cộng theo từng episode nên có thể trùng thời điểm giữa các track.

### 3. Kết luận nào của nhóm cần kiểm chứng thêm?

Em chưa chắc mức giảm recall của người đi bộ chủ yếu do mô hình. Em sẽ nhờ một người rà soát nhãn mà không xem dự đoán v2, sau đó chạy lại v1 và v2 trên cùng nhãn đã kiểm tra, giữ ngưỡng IoU 0,3. Em sẽ so sánh chênh lệch recall trước và sau sửa, tách riêng nhóm đủ điểm LiDAR và nhóm thưa điểm. Nếu chênh lệch vẫn lớn ở nhóm đủ điểm và nhãn ổn định, giả thuyết lỗi mô hình sẽ có thêm căn cứ.

## Phạm vi kiểm chứng

AI hỗ trợ biên tập, viết và chạy mã kiểm tra cục bộ để đối chiếu số liệu tổng hợp. Các phép kiểm trong báo cáo dựa trên tệp kết quả của nhóm, gồm đếm thao tác theo loại, cộng số frame theo loại lỗi và tính lại chênh lệch từ tử số, mẫu số. Sau khi `python check_setup.py` báo sẵn sàng, em đối chiếu kết quả chạy lại `python -m evalkit --metrics all` cho v2 và thêm `--v1` cho v1. Recall gộp (83,4% → 79,8%) và IDSW (49 → 94) khớp bảng nhóm. Công cụ `auto_triage_audit.py` cũng cho đúng hai số đếm 441/522 và 231/522 trên lớp người đi bộ. Để kiểm tra chéo kết quả sau sửa, em đối chiếu hai cách áp dụng cùng danh sách thao tác, lần lượt theo từng thao tác và theo từng dòng nhãn. Cả hai cách cho cùng TP, FP, FN, IDSW và Frag ở cả hai phiên bản. Đây là phép đo cục bộ bằng `evalkit`. Điểm khôi phục nhãn do coach chấm riêng.
