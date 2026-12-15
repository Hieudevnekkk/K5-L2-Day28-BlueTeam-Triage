# Cắt lát và phân tích theo thời gian · Nhóm 024 (`slices.md`)

## 1. Cắt lát theo Class — Lát làm thay đổi kết luận

| Class | v1 Recall (TP/GT) | v2 Recall (TP/GT) | Chênh lệch (v2 − v1) | Nhận định |
| --- | ---: | ---: | ---: | --- |
| `1 · Car` | 82,8% (`3808/4597`) | 82,4% (`3787/4597`) | −0,5% (`-21` TP) | Gần như không đổi |
| `2 · Truck` | 91,0% (`202/222`) | 91,0% (`202/222`) | 0,0% (`0` TP) | Giữ nguyên |
| `3 · Bus` | 80,6% (`125/155`) | 80,6% (`125/155`) | 0,0% (`0` TP) | Giữ nguyên |
| `4 · Cyclist` | 83,9% (`1107/1320`) | 82,8% (`1093/1320`) | −1,1% (`-14` TP) | Giảm nhẹ |
| **`5 · Pedestrian`** | **84,5%** (`441/522`) | **44,3%** (`231/522`) | **−40,2% (`-210` TP)** | **Hồi quy nghiêm trọng nhất: chiếm `210/245` (`85,7%`) tổng lượng TP bị mất của v2** |

Tên lớp theo hướng dẫn cuboid Ngày 24 (4 = Cyclist, 5 = Pedestrian). Kích thước trung vị của nhãn khớp với thứ tự này: lớp 4 là 2,3 × 0,8 × 1,4 m, lớp 5 là 0,8 × 0,8 × 1,7 m.

| Pedestrian theo khoảng cách | v1 Recall (TP/GT) | v2 Recall (TP/GT) | TP mất |
| --- | ---: | ---: | ---: |
| `< 20 m` | 91,7% (`121/132`) | 26,5% (`35/132`) | 86 |
| `20–40 m` | 89,7% (`217/242`) | 38,4% (`93/242`) | 124 |
| `>= 40 m` | 69,6% (`103/148`) | 69,6% (`103/148`) | 0 |

## 2. Cắt lát theo khoảng cách & số điểm LiDAR

| Lát cắt | v1 Recall (TP/GT) | v2 Recall (TP/GT) | Chênh lệch | Diễn giải |
| --- | ---: | ---: | ---: | --- |
| `< 20 m` | 90,1% (`1536/1704`) | 84,0% (`1432/1704`) | **−6,1%** | Giảm mạnh nhất ở vùng gần (nguy hiểm cao cho an toàn) |
| `20–40 m` | 84,0% (`2233/2659`) | 79,0% (`2100/2659`) | **−5,0%** | Tiếp tục suy giảm ở vùng trung bình |
| `>= 40 m` | 78,0% (`1914/2453`) | 77,7% (`1906/2453`) | −0,3% | Hầu như không đổi |
| `< 10 pts` | 22,3% (`238/1068`) | 21,9% (`234/1068`) | −0,4% | Cả v1 và v2 đều thấp do giới hạn cảm biến (`SNS`) hoặc hộp nhãn rỗng (`LBL`) |
| `10–49 pts` | 92,5% (`2198/2376`) | 87,7% (`2084/2376`) | **−4,8%** | Đủ điểm nhưng v2 vẫn bỏ sót mạnh (`MDL`) |
| `>= 50 pts` | 96,3% (`3247/3372`) | 92,5% (`3120/3372`) | **−3,8%** | Vật rất rõ nét nhưng v2 vẫn rớt (`MDL`) |

## 3. Phân tích theo vị trí frame & khoảng đứt dữ liệu (`ego.json`)

- **12 khoảng đứt trong `ego.json` (giá trị `null`), kèm độ dài theo `timestamps_ms`:**
  - `sequence_01`: không có.
  - `sequence_02`: `frame 27→28`, `48→49`, `51→52` (mỗi khoảng `1,5 s`).
  - `sequence_03`: **`frame 4→5` (`13,5 s`)**, `20→21` (`2,0 s`).
  - `sequence_04`: `frame 3→4` (`1,5 s`), `6→7` (`2,0 s`).
  - `sequence_05`: `frame 2→3` (`3,0 s`), **`19→20` (`13,5 s`)**, `25→26`, `28→29`, `35→36` (mỗi khoảng `1,5 s`).

| Lát thời gian | v1 Recall (TP/GT) | v2 Recall (TP/GT) | Chênh lệch |
| --- | ---: | ---: | ---: |
| `f00–19` | 88,0% (`2427/2758`) | 83,8% (`2310/2758`) | −4,2% |
| `f20–39` | 83,2% (`1808/2174`) | 79,2% (`1722/2174`) | −4,0% |
| `f40–59` | 76,9% (`1448/1884`) | 74,6% (`1406/1884`) | −2,2% |
| Quanh khoảng đứt (±1 frame) | 89,9% (`968/1077`) | 85,7% (`923/1077`) | −4,2% |
| Các frame còn lại | 82,2% (`4715/5739`) | 78,7% (`4515/5739`) | −3,5% |

- **Kết luận cắt lát:** Khoảng đứt không giải thích được phần lớn mức giảm. Vùng quanh khoảng đứt giảm nhỉnh hơn (`-4,2` so với `-3,5` điểm) nhưng chỉ chiếm `45/245` TP bị mất; `200/245` nằm ở các frame còn lại. Với IDSW, chỉ `5/94` ca của v2 xảy ra qua khoảng đứt, bằng đúng `5/49` của v1, nên khoảng đứt cũng không giải thích mức tăng `+45`. Yếu tố làm thay đổi kết luận là **v2 bỏ sót `Pedestrian`**: mất `210` TP, toàn bộ ở khoảng cách `< 40 m`, và `206/210` là hộp có `>= 10` điểm LiDAR.
