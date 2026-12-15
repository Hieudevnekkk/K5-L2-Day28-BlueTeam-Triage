# Thành viên và phân công · Day 28

- Tên nhóm: BlueTeam
- Mã nhóm dùng cho evalkit và giao diện: `024` (mọi người gõ đúng mã này, giữ nguyên đến lúc nộp)

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Nguyễn Hoàn Thiện | 2A202603123 | P2 · Trưởng nhóm, Trưởng phân loại | Dẫn T4, giữ `triage.json`, quyết định cuối ở ca khó, duyệt `fixes.csv` và `decision.md` |
| Vi Thanh Đức | 2A202603051 | P1 · Trưởng đánh giá | Dẫn T2–T3, giữ `metrics_repro.md` và `slices.md`, tính recall có trọng số |
| Nguyễn Minh Hiếu | 2A202603091 | P3 · Trưởng sửa nhãn | Dẫn T5, giữ `fixes.csv`, tìm track nghi lỗi nhãn từ đầu buổi |
| Phạm Tiến Dũng | 2A202603061 | P4 · Trưởng báo cáo | Dẫn T6, giữ `group_report.md`, `decision.md`, `present.pdf`, viết script cắt lát |
| Dương Quang Chung | 2A202603217 | P5 · Điều phối | Giữ giờ, repo, quyền đọc của coach, tag nộp và bảo mật dữ liệu |

Vai P1, P3, P4, P5 được chia ngẫu nhiên, sau đó Hiếu và Chung đổi vai cho nhau.

## Mục tiêu: hiểu bản chất bài

Câu hỏi của cả buổi: recall giảm từ 83,4% (v1) xuống 79,8% (v2) là do mô hình, nhãn, cảm biến hay quy trình?

Dự đoán lệch với nhãn chưa có nghĩa là mô hình sai, vì nhãn cũng có thể sai. Với mỗi episode, ai cũng phải trả lời được ba câu:

1. Số đo nào ủng hộ nguyên nhân đã chọn?
2. Giả thuyết nào còn lại, và số đo nào sẽ bác bỏ nó?
3. v1 có lỗi ở cùng chỗ không?

## Phân công theo thời gian

| Người | 0–45′ (T1–T3) | 45–90′ (T4) | 90–110′ (T5) | 110–135′ (T6) |
| --- | --- | --- | --- | --- |
| Thiện (P2) | Thống nhất cách ghi bằng chứng, lấy mẫu 40, chia episode theo sequence | 8 episode, phân xử ca khó, gộp `triage.json` | Duyệt từng thao tác sửa | Viết phần nguyên nhân, chốt quyết định |
| Đức (P1) | Tái lập số liệu v1 và v2, chốt các lát | 9 episode | Tính recall có trọng số | Kiểm mọi con số trong báo cáo |
| Hiếu (P3) | Quét bản đồ nhiệt 5 sequence, ghi track nghi lỗi nhãn | 6 episode, gom ứng viên sửa | Lập `fixes.csv`, tối đa 30 thao tác | Viết căn cứ sửa nhãn |
| Dũng (P4) | Viết script cắt lát, dựng khung báo cáo | 8 episode | Viết báo cáo và slide | Hoàn thiện `decision.md`, `present.pdf` |
| Chung (P5) | Lo repo, tìm khoảng đứt trong `ego.json` | 9 episode, giữ giờ | Soát định dạng, push tag `fixes-d28` | Gom báo cáo cá nhân, push tag `nop-d28` |

Phản biện chéo ở T4, mỗi người kiểm ít nhất 5 episode: Thiện → Đức → Hiếu → Dũng → Chung → Thiện (người đứng trước kiểm phần của người đứng sau).

## AI kết hợp con người giám sát

Chỉ dùng AI khi coach cho phép, theo [RULES.md](RULES.md).

| Việc | AI hỗ trợ | Con người giám sát |
| --- | --- | --- |
| Đo và cắt lát | Viết script, nhóm tự chạy trên máy | Đức đối chiếu với `evalkit`, kiểm tử số và mẫu số |
| Phân loại | Giải thích khái niệm, gợi ý phép đo phân biệt giả thuyết | Từng người xem BEV, tự gán mã và tự viết bằng chứng |
| Sửa nhãn | Viết script kiểm định dạng | Hiếu kiểm điểm LiDAR, Thiện duyệt |
| Báo cáo | Góp ý câu chữ và lập luận từ số tổng hợp | Dũng viết, Đức kiểm số |

- Không đưa `student_pack/`, ảnh, số liệu từng hộp hay từng episode lên công cụ AI bên ngoài.
- AI không gán mã cuối cùng, không duyệt sửa nhãn và không ra quyết định Release / Hold / Rework.
- Ghi lại gợi ý đã dùng và cách nhóm kiểm lại.

## Quyết định ca khó

Chuyển cho Thiện khi có một trong các dấu hiệu sau:

- Hai nguyên nhân cùng khớp với số đo.
- Người làm và người phản biện chọn mã khác nhau.
- Episode nằm gần khoảng đứt, hoặc v1 và v2 cùng lỗi.
- Không chắc hai ID có phải là một vật. Khi đó không gộp track.

Cách xử lý:

1. Người làm nêu mã đề xuất, số đo và giả thuyết còn lại trong 1 phút.
2. Người phản biện nêu số đo chống lại.
3. Thiện quyết định trong 2 phút. Nếu chưa đủ chứng cứ, chọn mã tạm và ghi phép đo tiếp theo vào `evidence`.
4. Với ca khó do Thiện làm, Đức phản biện trước khi Thiện chốt.

Không sửa nhãn cho khớp với dự đoán của v2. Thao tác thiếu căn cứ LiDAR thì bỏ.
