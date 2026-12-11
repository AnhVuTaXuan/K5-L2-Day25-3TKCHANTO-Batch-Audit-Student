# Ghi chú script · Nhóm 3TKCHANTO

1. **Quy tắc đo cả batch bắt được gì, với ngưỡng nào:**
   - `batch_rule_xy` (ngưỡng dịch tối ưu `(dx, dy)` có `hypot(dx, dy) >= 0.25 m` và tăng số điểm LiDAR trên mặt đất bên trong box `>= 20%`): bắt được **`lo1` (`L-XY`)** — dịch `(-0.4, +0.3)` m giúp số điểm bên trong box tăng từ `30,678` lên `45,707` (`+49.0%`), đồng thời độ lệch `median(box - pts_in)` của cả `Car`, `Cyclist`, `Pedestrian` đều lệch cùng hướng `dx ≈ +0.18..+0.21 m`, `dy ≈ -0.07..-0.25 m`.
   - `batch_rule_size` (ngưỡng `in_table_4_3 < 0.15` hoặc `e3_rate > 0.30` với `n >= 12`): bắt được **`lo4` (`L-SIZE`)** trên class `Car` (`n=135`): trung vị `(l, w, h) = (3.54, 1.49, 1.27) m` so với các lô cùng model (`~4.04 × 1.73 × 1.50 m`), `in_table_4_3_car = 0.0` (0/135 box lọt Bảng 4.3), `e3_rate_car = 0.356`. `Cyclist` và `Pedestrian` trong `lo4` vẫn bình thường (`in_table_4_3 = 0.967` và `0.600`).
   - `batch_rule_base` (ngưỡng `|median(base - ground_z)| > 0.30 m` với `n_gz >= 12`, fallback `REF_BASE`): bắt được **`lo6` (`L-Z`)** trên cả `Car` (`+0.518 m`, `n_gz=117`) và `Cyclist` (`+0.555 m`, `n_gz=56`), `Pedestrian` cũng cao tương tự (`median_base = -0.852 m` so với `-1.46 m`). Dùng `base - ground_z` loại bỏ được cảnh báo nhầm của starter `REF_BASE` trên các lô có mặt đường dốc/cao hơn (`lo1`, `lo3`, `lo4`).
   - `batch_rule_yaw` (ngưỡng `Cyclist` lệch yaw `> 135°` so với `Car` gần nhất trong `8 m` vượt `35%` với `n_pairs >= 10`): gắn cờ **`lo3` (`L-YAW`, `7/17 = 41.2%`)** và **`lo6` (`L-YAW`, `10/27 = 37.0%`)** như dấu hiệu nghi vấn để mở camera xác nhận trong T4.
   - `lo2` và `lo5` không kích hoạt quy tắc cả lô nào (`L-NONE`).

2. **Cảnh báo nhầm đã thấy (batch nào, vì sao):**
   - Trong bản starter gốc, `batch_rule_base` so trực tiếp với hằng số `REF_BASE` nên đã báo nhầm `L-Z` cho `lo1` (Cyclist `-1.183 m`, nhưng `med(base - ground_z)` chỉ `+0.209 m`), `lo3` (Pedestrian `-1.73 m`, `n=7` quá nhỏ và `base - ground_z = +0.005 m`), `lo4` (Cyclist `-1.139 m`, `base - ground_z = +0.213 m`). Sau khi chuyển sang `base - ground_z` với `n_gz >= 12`, các cảnh báo nhầm này đã biến mất.
   - `batch_rule_yaw` trên `lo3` (`41.2%`) và `lo6` (`37.0%`) có nguy cơ là cảnh báo nhầm nếu thực tế giao thông có nhiều xe máy/xe đạp đi làn đối diện hoặc cắt ngang `Car` đang đỗ/chạy — cần thành viên mở ảnh camera CVAT xác nhận ở T4 Pass 2 trước khi kết luận.

3. **Thứ script không bắt được và cách nhóm bù bằng cách mở box:**
   - Script chỉ đọc được pre-label và điểm LiDAR có sẵn nên **không bắt được**: thiếu box cho vật có thật (`E5`), sai nhãn class (`E4`, ví dụ nhận nhầm `Pedestrian` thành `Cyclist` hoặc `Car` thành `Truck`), đánh dấu `occluded` sai (`E8`), hướng đầu–đuôi 180° trên xe đơn lẻ hoặc khi không có `Car` lân cận (`E1`), và không phân biệt được `E6` (box ma) với vật ở xa bị thưa điểm (`< 5 điểm`).
   - **Cách bù ở T4:** Mỗi lô dù `L-NONE` (`lo2`, `lo5`) hay có cờ đều mở tối thiểu 2–3 box (gồm cả box ở cự ly xa `30–50 m`, box có `E6` hoặc `score` thấp, và ít nhất 2 `Cyclist` trên `lo3`/`lo6` kèm ảnh camera) để đối chiếu trực tiếp point cloud + 7 ảnh camera trong CVAT.
