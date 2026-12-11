# TK-2 · Co nhỏ kích thước toàn bộ class Car (L-SIZE) trên lô lo4

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** Toàn bộ 135 box `Car` trong `lo4` bị thu nhỏ đồng loạt xuống trung vị `(3,54; 1,49; 1,27) m` (`0/135` box = `0,0%` nằm trong Bảng 4.3, `E3 = 35,6%`), trong khi `Cyclist` (`in_table_4_3 = 96,7%`) và `Pedestrian` (`60,0%`) vẫn bình thường.
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_size`: `n_car=135`, `median_lwh_car=[3.54, 1.486, 1.274]`, `in_table_4_3_car=0.0`, `e3_rate_car=0.356`), nhỏ hơn mức trung vị `Car` ở 4 lô cùng model (`~4,04 × 1,73 × 1,50 m`) khoảng 14%–17%; `ket-qua/flags.csv` gắn 48 cờ `E3` và 36 cờ `E2` trên `Car`.
- **Ví dụ:** `s02f06:p26` (`pp_id=255`, Car, `E3`), `s02f06:p12` (`pp_id=726`, Car, `E3`), đối chiếu với `s02f27:p1` (`pp_id=817`, Cyclist bình thường).
- **Tác động:** Làm 135 box `Car` (`79,4%` số box của `lo4`) bị hụt kích thước (`E3`) và bỏ sót điểm LiDAR ở đầu/đuôi/nóc xe.
- **Đề nghị:** Kiểm tra cấu hình anchor size / scale post-processing cho riêng class `Car` trong pipeline pre-label.
- **Đã làm:** Chạy `scripts/fix_lot.py data/lo4/prelabel.json --out ket-qua/lo4_fixed.json --class Car --scale-l 1.14 --scale-w 1.17 --scale-h 1.17 --keep-base` sửa toàn bộ 135 `Car` (`ket-qua/fix_log.csv`). Sau sửa, `batch_report_sau_sua.json` hết cờ `L-SIZE`, trung vị `Car` tăng lên `4,04 × 1,74 × 1,49 m` (`54%` lọt Bảng 4.3, khớp các lô còn lại), tổng cờ box giảm tiếp từ `448` xuống `396`.
