# Cắt lát và phân tích theo thời gian · Nhóm 024 (`slices.md`)

## 1. Cắt lát theo Class — Lát làm thay đổi kết luận

| Class | v1 Recall (TP/GT) | v2 Recall (TP/GT) | Chênh lệch (v2 − v1) | Nhận định |
| --- | ---: | ---: | ---: | --- |
| `1 · Car` | 82,8% (`3808/4597`) | 82,4% (`3787/4597`) | −0,5% (`-21` TP) | Gần như không đổi |
| `2 · Truck` | 91,0% (`202/222`) | 91,0% (`202/222`) | 0,0% (`0` TP) | Giữ nguyên |
| `3 · Bus` | 80,6% (`125/155`) | 80,6% (`125/155`) | 0,0% (`0` TP) | Giữ nguyên |
| `4 · Pedestrian` | 83,9% (`1107/1320`) | 82,8% (`1093/1320`) | −1,1% (`-14` TP) | Giảm nhẹ |
| **`5 · Cyclist`** | **84,5%** (`441/522`) | **44,3%** (`231/522`) | **−40,2% (`-210` TP)** | **Hồi quy nghiêm trọng nhất: chiếm `210/245` (`85,7%`) tổng lượng TP bị mất của v2** |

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

- **Các khoảng đứt dữ liệu phát hiện từ `timestamps_ms`:**
  - `sequence_01`: không có khoảng đứt (`dt ≈ 1,0 s`).
  - `sequence_02`: `frame 27→28` (`1,5 s`), `frame 51→52` (`1,5 s`).
  - `sequence_03`: **`frame 4→5` (`13,5 s`)**, `frame 20→21` (`2,0 s`).
  - `sequence_04`: `frame 6→7` (`2,0 s`).
  - `sequence_05`: `frame 2→3` (`3,0 s`), **`frame 19→20` (`13,5 s`)**.

| Lát thời gian | v1 Recall (TP/GT) | v2 Recall (TP/GT) | Chênh lệch |
| --- | ---: | ---: | ---: |
| `f00–19` | 88,0% (`2427/2758`) | 83,8% (`2310/2758`) | −4,2% |
| `f20–39` | 83,2% (`1808/2174`) | 79,2% (`1722/2174`) | −4,0% |
| `f40–59` | 76,9% (`1448/1884`) | 74,6% (`1406/1884`) | −2,2% |
| Quanh khoảng đứt (`near_gap`) | 87,3% (`916/1049`) | 84,2% (`883/1049`) | −3,1% |
| Bình thường (`normal`) | 82,7% (`4767/5767`) | 79,0% (`4555/5767`) | −3,7% |

- **Kết luận cắt lát:** Khoảng đứt `13,5 s` ở `sequence_03` và `sequence_05` giải thích một phần các ca đổi ID (`PRC`), nhưng **không** giải thích được sự sụt giảm Recall tổng thể (vì `normal` giảm `-3,7%` còn mạnh hơn `near_gap` `-3,1%`). Nguyên nhân chính làm thay đổi hoàn toàn kết luận là **lỗi hồi quy của mô hình v2 trên lớp `Cyclist` (`-40,2%`) ngay ở vùng gần `<40 m` có đủ điểm LiDAR**.
