# Báo cáo cá nhân · Day 28

- MSSV: 2A202603051
- Họ và tên: Vi Thanh Đức
- Mã nhóm và vai trò: 024 (BlueTeam) · P1 Trưởng đánh giá

## Việc đã thực hiện

Tôi phụ trách hai chặng đầu, T2 (tái lập số liệu) và T3 (cắt lát), cùng phần recall có trọng số trong báo cáo nhóm.

- **Chuẩn bị:** đặt `student_pack/` vào repo, chạy `python check_setup.py` đến khi báo "Sẵn sàng.", dùng mã nhóm `024` cho `evalkit` và `error_triage.html`.
- **T2 · Tái lập số liệu** (`ket-qua/metrics_repro.md`): chạy `python -m evalkit --metrics all` cho v2 và thêm `--v1` cho v1, gộp và theo từng sequence. Ghi tử số và mẫu số cho recall và precision, ghi số đếm IDSW và Frag. Sau đó thử đổi đúng một yếu tố mỗi lần (`--iou 0.5`, `--iou 0.7`, `--consecutive-idsw`) để xem kết luận có nhạy với giao thức đo hay không.
- **T3 · Cắt lát** (`ket-qua/slices.md`): tính recall v1 và v2 trên cùng tập hộp nhãn, theo class, khoảng cách tới xe, số điểm LiDAR trong hộp nhãn (`support.csv`), vị trí trong sequence và vùng gần khoảng đứt dữ liệu (`ego.json`). Mỗi ô ghi tử số và mẫu số. Tôi chạy các phép đo bằng một script cục bộ gọi `load_seq` và `match_all` của `evalkit` (script này không nộp).
- **Recall có trọng số** (`report/team/group_report.md`, mục 2): cùng một bộ trọng số theo class cho v1 và v2, so với recall thường, IDSW báo riêng.

## Kiểm chứng và điều đã học

**Kết quả đã kiểm.** Số tái lập khớp số đội mô hình công bố ở cả 8 chỉ số gộp: recall v1 83,4% (5683/6816), v2 79,8% (5438/6816); precision 96,8% và 95,9%; IDSW 49 và 94; Frag 207 và 225. Tôi kiểm theo hai cách:

1. Đối chiếu từng chỉ số với thẻ báo cáo của đội mô hình (`student_pack/model_report.json`) và với giao thức họ ghi (BEV IoU ≥ 0,3, khớp tham lam, không xét class, cộng tử mẫu 5 sequence).
2. Đổi ngưỡng IoU thì kết luận không đổi: recall v1 và v2 là 82,1% và 78,6% ở IoU 0,5, 70,3% và 66,2% ở IoU 0,7. Khi chỉ đếm IDSW giữa hai frame liền kề (`--consecutive-idsw`), IDSW vẫn gần gấp đôi (27 và 51).

**Điều đã học từ lát cắt.** Recall gộp giảm 3,6 điểm % nhưng gần như toàn bộ nằm ở một lát: class 5 giảm từ 84,5% (441/522) xuống 44,3% (231/522), chiếm 210 trong 245 hộp mất (85,7%). Các class còn lại chỉ đổi từ 83,3% (5242/6294) xuống 82,7% (5207/6294). Phép kiểm: nếu class 5 giữ như v1 thì v2 đạt (5438 + 210) / 6816 = 82,9%, chỉ kém v1 0,5 điểm %. Mức giảm tập trung ở cự ly 10–40 m, nơi hộp có đủ điểm LiDAR, nên đây là dấu hiệu của lỗi mô hình (MDL) chứ chưa phải kết luận chắc chắn, vì chưa xem hết từng episode.

Có ba điều tôi rút ra:

- **Không dừng ở chỉ số gộp.** Recall có trọng số (bộ trọng số của nhóm) giảm từ 83,66% xuống 77,18%, tức 6,48 điểm %, nặng gần gấp đôi mức 3,6 điểm % của recall thường, vì trọng số cao đặt đúng vào lát bị mất nhiều.
- **Lát recall thấp ở cả hai bản thì không quy cho mô hình.** Hộp nhãn dưới 8 điểm LiDAR (888 hộp) có recall khoảng 8% ở cả v1 (73/888) và v2 (71/888); vùng gần khoảng đứt không thấp hơn vùng xa (v1 89,9%, 968/1077 so với 80,5%, 3284/4077). Vì vậy khoảng đứt không giải thích được phần giảm của v2 (với cách định nghĩa "gần khoảng đứt" tôi dùng: frame từ g−2 đến g+1).
- **Tên class phải được xác nhận.** Tên class lấy từ hướng dẫn cuboid Ngày 24, không có trong gói dữ liệu, và nhóm đã phải sửa nhầm lẫn Cyclist và Pedestrian sau khi nộp. Từ đó tôi ghi số class kèm tên theo bản hiện hành của nhóm, và coi tên class là giả định cần xác nhận với coach.

**Giới hạn.** Không có nhãn chuẩn nên các nguyên nhân MDL, LBL, SNS, PRC ở trên là giả thuyết từ số đo, không phải kết luận.

## Exit ticket (3 câu)

**1. Một phép đo phân biệt lỗi do nhãn với lỗi do mô hình khi cả hai cùng cho ra một episode miss, và vì sao.**
Số điểm LiDAR trong hộp nhãn (trung vị, nhỏ nhất) cùng khoảng cách tới xe, và v1 có khớp hộp đó không. Hộp 0 điểm dù ở gần thì mô hình nào cũng không thấy được, nên là lỗi nhãn (ví dụ `01-miss-L1106-40`: 15 frame, 0 điểm, 6,95 m). Hộp đủ điểm, ở gần, v1 khớp mà v2 trượt thì là lỗi mô hình (ví dụ `01-miss-L1369-42`: trung vị 37 điểm, 13,68 m, v1 khớp 11/13, v2 0/13).

**2. Vì sao dùng episode thay cho từng frame lỗi làm đơn vị phân tích? Ví dụ đếm theo frame cho kết luận khác.**
Một lỗi thật kéo dài nhiều frame, đếm theo frame thì đếm lặp và lỗi dài lấn át lỗi ngắn. Trong dữ liệu có 1009 episode (2033 frame lỗi): lỗi đổi ID chỉ 7,0% theo frame (143/2033) nhưng 12,3% theo episode (124/1009); 143 episode miss dài từ 3 frame chiếm 14,2% số episode nhưng 50,7% số frame miss (698/1378).

**3. Một kết luận của nhóm mà bạn chưa chắc chắn, và phép đo nào sẽ làm nó chắc chắn hơn.**
Kết luận class 5 tụt (84,5% → 44,3%) là lỗi mô hình (MDL). Tôi sẽ đo thêm trên 210 hộp bị mất: IoU cao nhất của v2 với từng hộp (bỏ sót hẳn hay chỉ lệch vị trí) và độ nhảy kích thước, hướng của nhãn trong các track đó.
