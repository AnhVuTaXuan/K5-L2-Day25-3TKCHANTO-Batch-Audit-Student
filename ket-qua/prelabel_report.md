# Pre-label có tiết kiệm công không · Nhóm 3TKCHANTO

Frame Day 24 đã đo: `s03f50` · bản CSV sau khi sửa: `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s03f50`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 7 | 1 | 3 | 3 | 4,4 |
| pre-label → Day 24 v1 | 5 | 1 | 5 | 5 | 7,0 |
| bản bạn sửa → Day 24 v1 | 5 | 4 | 2 | 2 | 4,6 |

Vẽ mới toàn bộ tốn 1 × số box (`11`). Sửa pre-label tiết kiệm được: **`60,0%`** trên bản bạn tự sửa (`(11 - 4,4) / 11 = 0,600`), và **`36,4%`** nếu so thẳng với `day24_v1.csv` (`(11 - 7,0) / 11 = 0,364`). Sau khi sửa 10 box đầu trên Job 40 (`local/t1_final.csv`), chi phí còn lại so với `day24_v1.csv` giảm từ `7,0` xuống `4,6`.

Một lỗi `checks.py` bắt được: **`E2` (`R_DAY`) trên `p6`, `p7` (`Cyclist`) và `p10` (`Car`)** · Một lỗi nó bỏ sót: **ngược hướng yaw ~180° ở `p8` (`Car`, `yaw=1,61` rad so với dòng xe `~4,7` rad) và 3 vật thật model bỏ sót (`E5`: 2 `Cyclist` và 1 `Bus`)**.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| `s03f50` | `p1` (`pp_id=0`) | Car | `0.95` | Khớp sát cụm điểm LiDAR (`688` điểm) và ảnh camera, chỉ tinh chỉnh nhẹ vị trí/kích thước |
| `s03f50` | `p4` (`pp_id=3`) | Car | `0.84` | Ở gần xe (`y=7,77 m`, `1203` điểm), khung box ôm đúng xe trên camera, giữ nguyên 100% |
| `s03f50` | `p2` (`pp_id=1`) | Car | `0.92` | `174` điểm rõ nét, hình dạng và hướng đúng theo làn xe trên camera |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| `s03f50` | `p8` (`pp_id=7`) | Car | `0.62` | Ở xa (`~39,2 m`), quá ít điểm (`26` điểm) nên model dự đoán ngược yaw 180° (`1,61 → 4,74 rad`) |
| `s03f50` | `p9` (`pp_id=8`) | Cyclist | `0.59` | Ít điểm (`34` điểm), đối chiếu camera không có xe đạp tương ứng (box ma, đã xóa) |
| `s03f50` | `p10` (`pp_id=9`) | Car | `0.52` | Điểm thưa (`53` điểm), `pp_score` thấp và dính cờ `E2` lệch độ cao đáy |

Tôi tin model ở **lớp `Car` ở cự ly gần/trung bình (`< 25 m`, `pp_score ≥ 0,80`, nhiều điểm LiDAR)** vì khung box khớp sát point cloud và camera, giúp tiết kiệm `60,0%` công sửa; ngược lại cần kiểm kỹ `Cyclist`, `Bus` bị sót và `Car` xa `> 30 m` ít điểm.
