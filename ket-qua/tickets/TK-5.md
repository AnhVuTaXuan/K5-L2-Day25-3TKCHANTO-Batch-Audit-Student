# TK-5 · Toàn bộ box lơ lửng trên mặt đất (L-Z) ở lô lo6

- **Mã:** TK-5
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ các class trong `lo6` (192 box: `Car` 128, `Cyclist` 59, `Pedestrian` 5) đều bị nâng cao lên khỏi mặt đường khoảng `+0,52` đến `+0,56 m` (`median(base - ground_z) = +0,535 m` trên 178 box có `ground_z`).
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_base`: `median_base_minus_gz_car=0.518` với `n_gz=117`; `median_base_minus_gz_cyclist=0.555` với `n_gz=56`); `ket-qua/flags.csv` gắn cờ `E2` cho 91/128 `Car` (`71,1%`), 40/59 `Cyclist` (`67,8%`), 4/5 `Pedestrian` (`80,0%`); `ket-qua/audit_log.csv` (`P1`, pass 2) xác nhận trên góc nhìn bên CVAT (`s01f43:p19` `pp_id=996` và `s01f43:p10` `pp_id=185` đáy box lơ lửng cao hơn mặt đất). Riêng dấu hiệu `L-YAW` trên `Cyclist` (`s01f56:p6` `pp_id=918`) đối chiếu camera thấy đi đúng hướng (cảnh báo nhầm của script).
- **Ví dụ:** `s01f43:p19` (`pp_id=996`, Car, `E2` `nang`), `s01f43:p10` (`pp_id=185`, Car, `E2` `nang`).
- **Tác động:** Làm 135/192 box (`70,3%`) vi phạm `E2 > 0,3 m` và gây sai lệch độ cao z nghiêm trọng nếu đưa vào sử dụng ngay.
- **Đề nghị:** Kiểm tra lại offset trục `z` (chiều cao gắn LiDAR / ground plane offset) của cấu hình sinh pre-label cho lô `lo6`.
- **Đã làm:** Chạy `scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.50` sửa toàn bộ 192 box (`ket-qua/fix_log.csv`). Sau sửa, `batch_report_sau_sua.json` hết cờ `L-Z` (`Car` `median_base = -1,73 m` khớp chuẩn `-1,74 m`), tổng cờ box giảm từ `509` xuống `448`. (Chờ xác minh thêm 2 box khác trên bản đã sửa).

