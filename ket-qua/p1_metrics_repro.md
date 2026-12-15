# Tái lập số liệu — Nhóm BlueTeam

Lệnh đã chạy:

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics sequence_0N [--v1]     (N = 1..5)
python -m evalkit --metrics all [--v1] --iou 0.5
python -m evalkit --metrics all [--v1] --iou 0.7
python -m evalkit --metrics all [--v1] --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0,0 điểm % | 5683 / 6816 | Khớp công bố khi dùng đúng giao thức (IoU ≥ 0,3, tham lam, không xét class, cộng tử mẫu 5 sequence) |
| Recall | v2 | 79,8% | 79,8% | 0,0 điểm % | 5438 / 6816 | Như trên |
| Precision | v1 | 96,8% | 96,8% | 0,0 điểm % | 5683 / 5869 | Như trên |
| Precision | v2 | 95,9% | 95,9% | 0,0 điểm % | 5438 / 5673 | Như trên |
| IDSW | v1 | 49 | 49 | 0 | 49 lần đổi ID | Đếm mọi lần đổi ID dự đoán giữa hai lần khớp của cùng track nhãn (kể cả khi có khoảng trống giữa hai lần khớp) |
| IDSW | v2 | 94 | 94 | 0 | 94 lần đổi ID | Như trên |
| Frag | v1 | 207 | 207 | 0 | 207 | Cộng (số đoạn khớp liên tiếp − 1) trên mỗi track nhãn có ≥ 1 lần khớp |
| Frag | v2 | 225 | 225 | 0 | 225 | Như trên |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. Recall giảm 83,4% → 79,8% = −3,6 điểm %; số hộp nhãn khớp giảm 245 (5683 → 5438) trên cùng mẫu số 6816. IDSW tăng 49 → 94 (+45, gần gấp đôi).

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% | 98,7% | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% | 100,0% | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% | 86,4% | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% | 98,7% | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% | 98,8% | 9 | 41 |
| **Gộp** | 6816 | 5869 | 5683 | 83,4% | 96,8% | 49 | 207 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% | 98,0% | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% | 98,9% | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% | 85,1% | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% | 97,5% | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% | 98,1% | 16 | 43 |
| **Gộp** | 6816 | 5673 | 5438 | 79,8% | 95,9% | 94 | 225 |

Recall giảm ở cả 5 sequence (−4,9 / −5,2 / −3,8 / −2,7 / −1,7 điểm % cho sequence_01…05). sequence_02 mất nhiều nhất (−5,2 điểm %, TP 987 → 931) và IDSW từ 0 lên 11. sequence_03 có precision thấp ở cả hai bản (86,4% và 85,1%) và recall thấp nhất (75,2% / 71,4%), đáng nghi vấn đề dữ liệu hơn là mô hình (cần kiểm ở T3, T4).

## Độ nhạy theo giao thức (gộp 5 sequence)

| Thử | Recall v1 | Recall v2 | Hiệu v1 − v2 | IDSW v1 / v2 | Frag v1 / v2 |
| --- | --- | --- | --- | --- | --- |
| IoU 0,3 (giao thức công bố) | 83,4% (5683/6816) | 79,8% (5438/6816) | 3,6 điểm % | 49 / 94 | 207 / 225 |
| IoU 0,5 | 82,1% (5598/6816) | 78,6% (5359/6816) | 3,5 điểm % | 48 / 92 | 221 / 233 |
| IoU 0,7 | 70,3% (4792/6816) | 66,2% (4509/6816) | 4,1 điểm % | 47 / 87 | 345 / 329 |
| `--consecutive-idsw` (IoU 0,3) | 83,4% | 79,8% | 3,6 điểm % | 27 / 51 | 207 / 225 |

Nhận xét: v2 thấp hơn v1 ở mọi ngưỡng IoU (3,5–4,1 điểm %), nên kết luận "v2 giảm recall" không phụ thuộc ngưỡng. Recall tuyệt đối tụt mạnh ở IoU 0,7 (−13 điểm % so với 0,3), chứng tỏ nhiều hộp khớp chỉ ở mức chồng lấn vừa phải. IDSW v2 vẫn gần gấp đôi v1 khi chỉ đếm lần đổi ID giữa hai frame liền kề (27 → 51), nên IDSW tăng không phải do cách đếm khoảng trống.

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3.
- Cách khớp: tham lam, cặp IoU cao nhất trước.
- Có xét class không: không.
- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia.
- Nếu có số không khớp công bố: không có chênh lệch, cả 8 chỉ số gộp khớp đúng số công bố; các phép thử `--iou` và `--consecutive-idsw` ở bảng trên chỉ để kiểm độ nhạy.
