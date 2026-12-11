# Kế hoạch kiểm định · Nhóm 3TKCHANTO

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (Lệch độ cao `L-Z`):** Một hoặc nhiều lô (đặc biệt các lô chỉ có 3 lớp `Car/Cyclist/Pedestrian` như `lo1, lo3, lo4, lo5, lo6`) có thể bị nâng hoặc hạ cả lô theo trục z do sai lệch cấu hình độ cao cảm biến / hậu xử lý. **Bác bỏ nếu** trung vị độ lệch đáy box so với mặt đất cục bộ `median(base - ground_z)` của mọi lớp có ≥ 12 box đều nằm trong `[-0.30, +0.30] m`, hoặc khi mở ≥ 3 box trong CVAT (góc nhìn bên) thấy đáy box chạm đúng cụm điểm mặt đất.
- **H2 (Co giãn kích thước `L-SIZE`):** Một lô có thể bị sai hệ số kích thước cho một hoặc nhiều lớp (ví dụ `Car` bị thu nhỏ/phóng to đồng loạt so với chuẩn 4,42 × 1,80 × 1,55 m). **Bác bỏ nếu** trung vị `(l, w, h)` của từng lớp nằm trong khoảng Bảng 4.3, tỉ lệ box lọt Bảng 4.3 ≥ 15% và tỉ lệ cờ `E3` ≤ 30%, đồng thời khi mở box trong CVAT không thấy box bao thiếu/thừa cụm điểm LiDAR một cách hệ thống.
- **H3 (Dịch mặt bằng `L-XY`):** Một lô có thể bị dịch toàn bộ tọa độ `(x, y)` so với point cloud (do lệch calib LiDAR hoặc dịch hệ tọa độ). **Bác bỏ nếu** tâm box khớp với vùng điểm LiDAR trên mặt bằng (dịch `(dx, dy)` tối ưu tăng lượng điểm trên mặt đất bên trong box < 20%), hoặc khi mở ≥ 3 box trên mặt bằng (BEV) trong CVAT thấy cạnh box ôm sát cụm điểm xe.
- **H4 (Ngược hướng `L-YAW`):** Một lô có thể bị xoay ngược yaw (ví dụ 180° trên `Cyclist` hoặc `Car`). **Bác bỏ nếu** tỉ lệ `Cyclist` ngược hướng (> 135° so với `Car` gần nhất trong 8 m) ≤ 35%, hoặc khi mở ≥ 2 box kèm ảnh camera trong CVAT thấy đầu xe/người đi xe đạp hướng đúng chiều di chuyển thực tế (tức cảnh báo của script là do xe chạy ngược chiều trên làn đối diện).

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box trừ mặt đất `base - ground_z` (fallback `REF_BASE`) | Car, Truck, Bus, Cyclist, Pedestrian | Mặt đất cục bộ `ctx.ground_z` và đáy tham chiếu README | `|median(base - ground_z)| > 0.30 m` (n_gz ≥ 12) |
| Trung vị `(l, w, h)`, tỉ lệ trong Bảng 4.3, tỉ lệ cờ `E3` | Car, Truck, Bus, Cyclist, Pedestrian | Bảng 4.3 (`SIZES`) | `trong_bang_4_3 < 0.15` hoặc `E3 > 0.30` (n ≥ 12) |
| Độ lệch `box - mean(points_in)` và độ tăng điểm trên mặt đất khi dịch `(dx, dy)` | Tất cả class (tính gộp & theo class) | Điểm LiDAR thực tế trong `ctx.points_in` và lân cận ±1.2 m | Dịch ≥ 0.25 m giúp tăng điểm ≥ 20% |
| Tỉ lệ `Cyclist` lệch yaw > 135° so với `Car` gần nhất ≤ 8 m | Cyclist | `Car` lân cận trong 8 m (`ctx.neighbors`) | `> 0.35` (n_cặp ≥ 10) — bắt buộc xem camera xác nhận |
| Tỉ lệ box dính cờ `E2`, `E3`, `E6` theo lô × class × cự ly | Car, Truck, Bus, Cyclist, Pedestrian | Quy tắc box Day 24 (`rule_base`, `rule_size`, `rule_points`) | Dùng để chọn box ưu tiên mở ở Vòng 2 |

## 3. Ngân sách 40 lần mở box

Phân bổ ngân sách căn cứ theo số lượng box ban đầu từ `check_setup.py --data data --counts` (`lo1`: 220 box, `lo2`: 145 box, `lo3`: 183 box, `lo4`: 170 box, `lo5`: 182 box, `lo6`: 192 box; tất cả đều có 6 frame):

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 3 | 2 | 1 | 6 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 1 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 4 | 2 | 1 | 7 |
| **Cộng** | **0** | **22** | **12** | **6** | **40** |

Cách rút box: Ở Vòng 2, ưu tiên chọn 2–3 box bị script gắn cờ nặng nhất (hoặc đại diện cho lỗi cả lô nghi ngờ từ `flags.csv` / `batch_report.json`) + 1 box ngẫu nhiên (theo seed mã nhóm) ở các class/khoảng cách khác nhau; Ở Vòng 3, mở ít nhất 2 box **khác** chưa mở ở Vòng 2 để xác minh sau khi sửa (hoặc kiểm tra chéo nếu lô không sửa). T1 đo trên frame Day 24 của nhóm nên không tiêu vào 40 lượt của 6 lô hôm nay (nếu có phát sinh mở thuộc 6 lô sẽ trừ thẳng và ghi mục 5).

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** mở tối đa **3–4 box** (không vượt tổng 40 toàn nhóm), xem cả góc nhìn bên (side view), góc nhìn trên (BEV) và ảnh camera để xác nhận trước khi quyết định sửa cả batch. Nếu đã thấy cùng một lỗi hệ thống lặp trên 3/3 box mở kèm bằng chứng từ ảnh camera và script, dừng mở thêm và tiến hành tính tham số sửa cả lô.
- **Coi batch không có lỗi hàng loạt khi:** không có chỉ số cả lô nào vượt ngưỡng hoặc cảnh báo của script đã bị bác bỏ khi xem ảnh camera (ví dụ xe/cyclist chạy ngược làn thực tế); vẫn mở ngẫu nhiên **2–3 box** ở Vòng 2/3 (chọn từ cả box không có cờ và box ở cự ly > 15 m) để tránh bỏ sót lỗi mà script không bắt được (`E4`, `E5`).
- **Kết luận là lỗi hàng loạt khi:** (1) Chỉ số script (`batch_report.json`) vượt ngưỡng trên một lớp/toàn lô có đủ mẫu (`n ≥ 12`), (2) Độ lệch khác biệt rõ rệt so với các lô còn lại, và (3) Có ít nhất 2–3 box mở trực tiếp trong CVAT (kèm camera/LiDAR) xác nhận cùng một hướng/độ lớn sai lệch.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- (Chưa có thay đổi; nếu phát sinh sau 15:00 ghi theo dạng: `thay đổi <hh:mm>: <nội dung> vì <lý do>`)

- thay đổi 16:20 GMT+7 ngày 11/12/2026: theo yêu cầu Minh tái kiểm 2 ca PENDING lo2 và xác minh L-XY lo1 độc lập, P2 phát sinh 5 lượt (2 mở lại lo2, 3 Car lo1 ngoài vùng cảm biến ở 3 frame khác). Tổng lượt P2 đã ghi là 12 (lo1=7, lo2=5), không xóa 7 lượt trước. Cần P1 gộp các lượt P1/P3 để tính ngân sách thật. Nếu 6 lượt dự phòng ban đầu chưa dùng thì 5 lượt này dùng 5/6 dự phòng chung, tổng cơ sở T4 từ34 lên39; chỉ còn1 lượt dự phòng cho kế hoạch đó. Không coi riêng log P2 là tổng ngân sách nhóm. Phép dịch thử chỉ đo bằng script/local, chưa mở box sau sửa, không tính thành vòng3 đã hoàn tất.

- cập nhật ngày11/12/2026: P2 kiểm chéo2box lo5 trong phân bổ vòng3 gốc bằng camera/điểm local vì Browser Use mất kết nối; chưa mở UI CVAT. Bảo thủ ghi2dòng opened=Y,pass=3,fixed=N và nêu phương pháp. Tổng P2 từ12→14, không thêm dự phòng ngoài5lượt đã ghi; cần gộp P1/P3 để kiểm tổng40. Nếu phải mở lại UI,cần tính thêm lượt trước khi thực hiện. lo6 sau sửa/QC chưa thực hiện vì thiếu nhãn cuối.

- thay đổi 16:51 GMT+7 ngày11/12/2026: Minh duyệt gói F1/F2/F3;P2 thay phần kiểm lo1 sau sửa dự kiến P3, xem2box khác s01f29:p2 và s05f39:p32 bằng camera/điểm local;ghi2lượt pass3, tổngP2=16. Không nhận2box dự kiến cũ s04f15:p17/s05f39:p18 vì đều gần vùng ego. NếuP3 đã kiểm phần này trước đó phải cộng cảlượt,không xóa lịch sử;chưa có logP1/P3 nên chưa xác nhận tổng40. Ca p32 còn E2 từbản gốc;không mở thêm hoặc sửa ngoàigói.

- thay đổi 17:06 GMT+7 ngày11/12/2026: Minh duyệt hạ riêng lo1/s05f39:p32 pp_id931;P2 mở lại kiểm side local sau hạdz−0,7725m,ghi thêm1lượt pass3. TổngP2=17;dùng nốt1dựphòng nếu5lượt phát sinh trước là toànbộ dựphòng đãdùng. Cơsở34+6=40 chỉkhi không cólượttrùng/dựphòng khác;phải gộp P1/P3 đểxác nhận. Khôngmở thêmT4. E2đãhết;chưa xác nhận class/QC.

- thay đổi 19:09 GMT+7 ngày 11/12/2026: Văn(P3) uỷ quyền AI kiểm bổ sung và sửa lo6 dz=-0,54m trên192box, xác minh2box khác trong UI CVAT task2830649. P3 có19lượt audit:5lượt chẩn đoán bổ sung lo5/lo6,2lượt xác minh lo6,4lo3+4lo4+2lo1+2lo2 bằng camera/điểm local được ghi bảo thủ opened=Y; không nhận là UI trên máy Minh/Vũ. Tổng log đang có36=P2(17)+P3(19); thiếu log riêngP1 nên chưa xác nhận tổng nhóm<=40. Không xoá lượt P2 hoặc lượt trùng. QC19box P3 là lượt riêng, không tính40. Phần local không thay thế yêu cầu UI nếu Coach không chấp nhận; mở lại sẽ phải cộng thêm lượt và kiểm ngân sách trước.
