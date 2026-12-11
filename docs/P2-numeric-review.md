# P2 — số liệu đã tái tính trước kiểm trực quan

Nguồn: prelabel.json và phép đo local qua src/batch_checks.py. Đây là sàng lọc số liệu; chưa phải quan sát camera, audit đã mở hay QC đã chấm. Không thay thế batch_report hoàn chỉnh của P1.

## Lo3 và lo4

| Lô | Class | n trong 50 m | Trung vị dài × rộng × cao (m) | Trong cả ba khoảng Bảng 4.3 | E3 starter |
| --- | --- | ---: | --- | ---: | ---: |
| lo3 | Car | 138 | 4.0191 × 1.7367 × 1.4953 | 84/138 | 1/138 |
| lo3 | Cyclist | 38 | 1.8879 × 0.7100 × 1.7415 | 37/38 | 0/38 |
| lo3 | Pedestrian | 7 | 0.8790 × 0.7803 × 1.7832 | 5/7 | 1/7 |
| lo4 | Car | 135 | 3.5398 × 1.4863 × 1.2741 | 0/135 | 48/135 |
| lo4 | Cyclist | 30 | 1.9013 × 0.6845 × 1.7688 | 29/30 | 0/30 |
| lo4 | Pedestrian | 5 | 0.8408 × 0.7574 × 1.7433 | 3/5 | 1/5 |

E3 starter dùng cận Bảng 4.3 nới ±15%; cột trong bảng dùng cận nguyên. Vì vậy lo4 Car 0/135 trong bảng và 48/135 E3 là hai chỉ số khác nhau.

| Lô | Cyclist có Car gần nhất ≤8 m | Lệch yaw >135° |
| --- | ---: | ---: |
| lo3 | 17 | 7/17 |
| lo4 | 15 | 3/15 |

lo3 có 7 cờ: s01f33:p6 (165.02°), s01f33:p23 (153.63°), s03f14:p17 (177.07°), s03f14:p25 (177.25°), s03f45:p3 (175.72°), s03f45:p29 (171.97°), s05f24:p26 (170.46°). Chưa xác nhận ngược hướng thật.

## Độ lệch đáy so mặt đất ước lượng — bản gốc

| Lô | Class | n đo ground hợp lệ | Trung vị base−ground_z (m) |
| --- | --- | ---: | ---: |
| lo1 | Car | 131 | +0.0676 |
| lo1 | Cyclist | 67 | +0.2089 |
| lo1 | Pedestrian | 9 | +0.1252 |
| lo2 | Bus | 2 | +0.1330 |
| lo2 | Car | 55 | +0.0791 |
| lo2 | Cyclist | 28 | +0.1161 |
| lo2 | Pedestrian | 13 | +0.1686 |
| lo2 | Truck | 6 | -0.0803 |
| lo6 | Car | 117 | +0.5178 |
| lo6 | Cyclist | 56 | +0.5547 |
| lo6 | Pedestrian | 5 | +0.8732 |
| lo5 | Car | 114 | +0.1433 |
| lo5 | Cyclist | 49 | +0.0265 |
| lo5 | Pedestrian | 10 | +0.4940 |

ground_z là phân vị 5% trong vành 0–4 m quanh footprint theo starter, có kiểm số điểm nền. Đường dốc, vỉa hè hoặc cụm điểm lẫn vật có thể làm ước lượng sai; cần kiểm trực quan trước gán E2/L-Z.

## Phép dịch lo1 chỉ thử trong bộ nhớ

Trên 219 box trong 50 m, dx=-0,4 m, dy=+0,3 m làm trung bình tổng điểm trong cuboid 138,840 → 208,192 (+49,95%). Không áp phép dịch vào file/CVAT. Không đồng nhất với chỉ số bàn giao 30,678 → 45,707. Tăng điểm chưa chứng minh tâm đúng.

## Bảng tìm 11 ca P2 — chưa mở

| Vòng | Lô | Frame:pN | pp_id gốc | Class | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 2 | lo1 | s01f59:p40 | 233 | Car | Chờ kiểm trực quan |
| 2 | lo1 | s03f21:p1 | 404 | Car | Chờ kiểm trực quan |
| 2 | lo1 | s03f49:p19 | 790 | Car | Chờ kiểm trực quan |
| 2 | lo1 | s03f49:p8 | 11 | Cyclist | Chờ kiểm trực quan |
| 2 | lo2 | s05f28:p4 | không có | Car | Không có pp_id, nhờ P1 đối chiếu frame/hình học |
| 2 | lo2 | s03f33:p10 | không có | Pedestrian | Không có pp_id, nhờ P1 đối chiếu frame/hình học |
| 2 | lo2 | s05f28:p26 | không có | Truck | Không có pp_id, nhờ P1 đối chiếu frame/hình học |
| 3 | lo6 | s01f56:p28 | 712 | Car | Cần bản sau sửa, đối chiếu pN/pp_id lại |
| 3 | lo6 | s03f57:p30 | 170 | Car | Cần bản sau sửa, đối chiếu pN/pp_id lại |
| 3 | lo5 | s01f40:p29 | 634 | Pedestrian | Chờ kiểm trực quan |
| 3 | lo5 | s02f33:p11 | 186 | Car | Chờ kiểm trực quan |
