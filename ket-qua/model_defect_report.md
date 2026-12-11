# Báo cáo lỗi model · Nhóm 3TKCHANTO

## 1. Tóm tắt

Trong 6 lô pre-label, `ket-qua/batch_report.json` và đối chiếu kiểm định cho thấy 3 lô mắc lỗi cả lô rõ rệt: **`lo1`** (`L-XY`, dịch mặt bằng toàn lô — đã sửa riêng 142 `Car` theo `(-0,4; +0,3) m` và hạ `s05f39:p32`), **`lo4`** (`L-SIZE` trên riêng 135 `Car`, co nhỏ về `3,54 × 1,49 × 1,27 m` — đã phóng đại `--scale-l 1.14 --scale-w 1.17 --scale-h 1.17 --keep-base`), và **`lo6`** (`L-Z`, toàn bộ 192 box bay cao `+0,52..+0,56 m` khỏi mặt đất — đã hạ `--dz -0.50`). Các lô **`lo2`** (`L-NONE`, sửa 1 ca `E4` ego `Truck -> Car`) và **`lo5`** (`L-NONE`, xóa 1 box ma cây `E6` và bật `occluded` 1 ca `E8`) không có lỗi cả lô. Dấu hiệu `L-YAW` trên `lo6` đã được xác nhận camera (`pp_id=918`) là cảnh báo nhầm; sau khi sửa, tổng cờ box trên 6 lô giảm từ `516` xuống `396`.

## 2. Lỗi theo class × khoảng cách × batch

Số liệu cờ box (`E2`, `E3`, `E6`) trích từ `ket-qua/flags.csv` trên bộ gốc trước khi sửa (trong bán kính 50 m):

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 (34%) | 22/55 (40%) | 24/57 (42%) | `ket-qua/flags.csv` (E2:50, E3:1, E6:12) |
| lo1 | Cyclist | 7/9 (78%) | 23/35 (66%) | 8/25 (32%) | `ket-qua/flags.csv` (E2:35, E6:4) |
| lo1 | Pedestrian | 0/1 (0%) | 2/3 (67%) | 4/5 (80%) | `ket-qua/flags.csv` (E2:5, E3:1, E6:2) |
| lo2 | Car | 1/17 (6%) | 3/17 (18%) | 4/27 (15%) | `ket-qua/flags.csv` (E2:7, E3:1) |
| lo2 | Truck | 0/3 (0%) | 1/3 (33%) | 0/2 (0%) | `ket-qua/flags.csv` (E2:1) |
| lo2 | Bus | 0/0 | 0/0 | 1/2 (50%) | `ket-qua/flags.csv` (E3:1) |
| lo2 | Cyclist | 0/3 (0%) | 5/16 (31%) | 4/11 (36%) | `ket-qua/flags.csv` (E2:5, E3:8) |
| lo2 | Pedestrian | 1/3 (33%) | 0/5 (0%) | 1/5 (20%) | `ket-qua/flags.csv` (E2:2, E6:1) |
| lo3 | Car | 4/31 (13%) | 6/43 (14%) | 23/64 (36%) | `ket-qua/flags.csv` (E2:30, E3:1, E6:4) |
| lo3 | Cyclist | 4/9 (44%) | 5/15 (33%) | 6/14 (43%) | `ket-qua/flags.csv` (E2:15) |
| lo3 | Pedestrian | 0/0 | 1/3 (33%) | 2/4 (50%) | `ket-qua/flags.csv` (E2:2, E3:1) |
| lo4 | Car | 17/28 (61%) | 24/51 (47%) | 24/56 (43%) | `ket-qua/flags.csv` (E2:36, E3:48, E6:9) |
| lo4 | Cyclist | 3/4 (75%) | 10/16 (62%) | 1/10 (10%) | `ket-qua/flags.csv` (E2:14) |
| lo4 | Pedestrian | 0/0 | 0/2 (0%) | 2/3 (67%) | `ket-qua/flags.csv` (E2:2, E3:1) |
| lo5 | Car | 8/29 (28%) | 17/36 (47%) | 16/58 (28%) | `ket-qua/flags.csv` (E2:36, E6:10) |
| lo5 | Cyclist | 3/4 (75%) | 9/24 (38%) | 6/21 (29%) | `ket-qua/flags.csv` (E2:18) |
| lo5 | Pedestrian | 2/2 (100%) | 3/6 (50%) | 2/2 (100%) | `ket-qua/flags.csv` (E2:7, E3:3) |
| lo6 | Car | 29/32 (91%) | 32/51 (63%) | 32/45 (71%) | `ket-qua/flags.csv` (E2:91, E6:8) |
| lo6 | Cyclist | 9/9 (100%) | 25/31 (81%) | 6/19 (32%) | `ket-qua/flags.csv` (E2:40) |
| lo6 | Pedestrian | 0/0 | 2/3 (67%) | 2/2 (100%) | `ket-qua/flags.csv` (E2:4) |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | `quy trình` / `cảm biến` | `batch_report.json`: dịch `(-0,4; +0,3) m` tăng điểm trên mặt đất `+49,0%` (`30.678 -> 45.707`); `audit_log.csv` (`P2`) xác nhận `E7` lệch khỏi cụm điểm trên camera `cam03`/BEV. |
| lo2 | `nhãn` (lỗi lẻ ego/đơn chiếc, không lỗi cả lô) | Không có cờ cả lô (`L-NONE`); có 31 box ngoài 50 m và để trống `pp_score`; sửa `s05f28:p26` ego `Truck -> Car` (`E4`). |
| lo3 | `quy trình` (chưa xác minh camera đầy đủ ở `L-YAW`) | `batch_rule_yaw` báo `7/17` (`41,2%`) Cyclist lệch `> 135°` so với Car trong 8 m; tương tự `lo6` có nguy cơ do xe đi ngược làn. |
| lo4 | `model` | 135 `Car` có trung vị `(3,54; 1,49; 1,27) m`, `0,0%` lọt Bảng 4.3, `E3 = 35,6%`, trong khi `Cyclist` bình thường (`96,7%` trong Bảng 4.3). |
| lo5 | `model` (lỗi lẻ đơn chiếc, không lỗi cả lô) | Không có cờ cả lô (`L-NONE`); xóa 1 box cây `E6` (`s01f40:p29`) và bật `occluded` (`s02f33:p11`). |
| lo6 | `cảm biến` / `quy trình` | `median(base - ground_z)` = `+0,518 m` (`Car`, `n=117`) và `+0,555 m` (`Cyclist`, `n=56`); `audit_log.csv` (`P1`) xác nhận `pp_id=996`, `185` bay cao trên CVAT; `pp_id=918` đúng hướng. |

## 4. So với Day 24

Đối chiếu trực tiếp từ nhật ký Day 24 của nhóm (`K5-L2-DAY24`, `self-review-L2.md` của P1 và `audit_log_r2.csv` của P2):
1. **Lỗi thuộc tính bị che khuất (`E8`) và thiếu phát hiện (`E5`) vẫn bị script bỏ sót:** Ở Day 24 vòng 2, `14/17` dòng audit của P2 là lỗi `E8` (`0/14` được script Day 24 bắt cờ, ví dụ `L2 s01f44 shape 7379` bị xe gần che thân); ở Day 25, các quy tắc LiDAR của `batch_checks.py` tiếp tục không tự bắt được `E8` (như `lo5 s02f33:p11` bị hàng rào che một phần) và `E5` (như T1 `s03f50` model bỏ sót 2 `Cyclist` + 1 `Bus`), buộc phải đối chiếu 7 ảnh camera.
2. **Lỗi ngược hướng (`E1`) và sai độ cao đáy (`E2`) / kích thước (`E3`) lặp lại ở cự ly xa và thiếu điểm:** Ở Day 24 `L2`, tác giả phải sửa `6` ca ngược đầu ~180° (`r0_L2 -> r1_L2_T`) và vẫn còn sót `3` ca `E2` (`s03f36 #4756`, `s03f50 #4778`, `s05f19 #4824/#4836`) cộng `1` ca `E3` (`Truck` rộng `4,00 m`) sau kiểm tra; ở Day 25, thay vì chỉ xuất hiện rải rác ở từng xe, các lỗi sai độ cao (`lo6 L-Z`) và sai kích thước (`lo4 L-SIZE`) xuất hiện có hệ thống ở quy mô cả lô.

## 5. Chưa xem

- Trong giới hạn ngân sách `40` lượt soi T4, nhóm ưu tiên mở `lo1`, `lo2`, `lo5`, `lo6` (cộng T1 `s03f50`); các box ở cự ly xa `30–50 m` thuộc class ít mẫu (`Pedestrian`: chỉ `5–14` box/lô) và lỗi bỏ sót vật thật toàn cảnh (`E5`) trên từng frame chưa được quét 100%, đồng thời dấu hiệu `L-YAW` của `lo3` chưa hoàn tất mở camera xác minh đầy đủ trước khi chốt mẫu QC.
