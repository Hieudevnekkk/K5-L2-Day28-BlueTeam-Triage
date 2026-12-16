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

Tổng số dòng là 12 + 10 + 8 = 30, đúng giới hạn của bài. Cả 30 thao tác đều thuộc `sequence_01`. Trong khi đó, nhóm phân loại 10/40 episode là `LBL`. Hai số này đo hai việc khác nhau. Một episode có thể cần nhiều thao tác, còn danh sách sửa chỉ bao phủ một sequence. Vì vậy, em chưa thể kết luận đã xử lý hết lỗi nhãn hay recall đã tăng sau khi sửa.

**Kiểm tra mức giảm recall.** Từ [bảng chỉ số](../../ket-qua/metrics_repro.md), số hộp khớp giảm từ 5.683 xuống 5.438 trên cùng 6.816 hộp nhãn. Đối chiếu [bảng cắt lát](../../ket-qua/slices.md), riêng lớp người đi bộ giảm từ 441/522 xuống 231/522, tương ứng 40,2 điểm phần trăm. Mức giảm ròng của lớp này chiếm 210/245 ≈ 85,7% mức giảm ròng toàn bộ tập.

Điều em rút ra là cần giữ tiêu chí sửa nhãn độc lập với dự đoán v2. Nếu dịch hộp theo dự đoán để tăng số lần khớp, em có thể che mất lỗi bỏ sót người đi bộ. Em đồng ý với [quyết định Rework](../../ket-qua/decision.md) và đề xuất đo lại cả hai phiên bản trên cùng bộ nhãn đã được kiểm tra.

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

AI hỗ trợ biên tập và tạo lệnh thống kê cục bộ để đối chiếu số liệu tổng hợp. Các phép kiểm trong báo cáo dựa trên tệp kết quả của nhóm, gồm đếm thao tác theo loại, cộng số frame theo loại lỗi và tính lại chênh lệch từ tử số, mẫu số. Sau khi `python check_setup.py` báo sẵn sàng, em đối chiếu kết quả chạy lại `python -m evalkit --metrics all` cho v2 và thêm `--v1` cho v1. Recall gộp (83,4% → 79,8%) và IDSW (49 → 94) khớp bảng nhóm. Công cụ `auto_triage_audit.py` cũng cho đúng hai số đếm 441/522 và 231/522 trên lớp người đi bộ. Các kết quả này được đo trên nhãn gốc. Hiệu quả sau khi áp dụng `fixes.csv` vẫn cần được đo riêng.
