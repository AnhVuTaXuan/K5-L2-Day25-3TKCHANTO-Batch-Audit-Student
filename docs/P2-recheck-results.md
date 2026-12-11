# P2 — tái kiểm PENDING và xác minh L-XY

> Gói sửa đã được Minh duyệt và áp dụng. Kết quả hiện hành: [P2-applied-fixes.md](P2-applied-fixes.md), bàn giao [P2-final-handoff.md](P2-final-handoff.md). Tổng P2 hiện16sự kiện. Các trạng thái đề xuất/chờ duyệt bên dưới là lịch sử trước lần áp dụng.
## Kết quả cập nhật

- lo2 s03f33:p10 Pedestrian: **OK theo các tiêu chí đã kiểm**. Calibration dự báo người ở cam08 (u≈957,v≈496, depth≈11,21m). Cam08 cho thấy người thật đứng trên vỉa hè; side/biểu đồ điểm cục bộ cho nhiều mức nền. Mặt đỡ vỉa hè đã xác định trực quan có11điểm trong dải z[-1,52;-1,42], median=-1,45176m. Đáy box=-1,23005m, lệch+0,22171m, dưới ngưỡng E2 0,3m. LWH trong Bảng4.3. Giá trị ring4m +0,4807m dùng nền đường thấp hơn, không đủ để kết luận E2. Đây là đánh giá mặt đỡ thấy được, không suy toàn vùng lân cận là mặt phẳng.
- lo2 s05f28:p26: **E4 chinh, sai class Truck thay vì Car/xe con-SUV thu dữ liệu**. Đã xem bộ7camera và kiểm calibration: tâm box cách cảm biến0,218m; 5 tâm quang học cam01/03/07/08/09 nằm trong cuboid. Phần thân xe nền tảng quan sát trong camera là xe con/SUV; không có căn cứ coi đây là một Truck độc lập ngoài đường. Minh xác nhận Coach cho phép gán nhãn ego, nên không loại box chỉ vì nó thuộc xe thu dữ liệu và không ghi E6. Đề nghị đổi riêng class sang Car sau duyệt; chưa sửa CVAT. Quy định ego là thông tin Coach qua Minh, không phải Coach đã duyệt box này.
- lo1: **xác nhận dấu hiệu L-XY trên mẫu3 Car ở3 frame** bằng camera vật thật và BEV điểm cục bộ. Cả3 bị hụt hai biên cùng hướng; dịch thử(-0,4;+0,3)m, norm0,5m, ôm các bề mặt xe tốt hơn. Ghi E7 chinh cho từng ca. Phạm vi trực quan đã xác nhận là3Car này, không khẳng định mọi220box đều sai.

| Frame:pN | pp_id / ServerID bản sao | Cự ly (m) | Điểm footprint theo cách đếm P1, gốc→dịch thử |
| --- | --- | ---: | ---: |
| s01f59:p10 | 603 / 7854 | 10,16 | 340→846 |
| s03f49:p39 | 201 / 7954 | 15,32 | 146→691 |
| s04f15:p22 | 72 / 7981 | 14,50 | 201→935 |

Đã dùng camera03 phóng to cho3 xe; các biểu đồ BEV nền sáng vẽ trực tiếp từ point cloud local để khắc phục canvas CVAT quá tối. Biểu đồ thể hiện gốc và phép dịch giả định, có nhãn NOT APPLIED, không thay điểm hoặc nhãn; lưu local, không đưa hình lên Git. Plot dùng ngưỡng z đáybox+0,2m; số capture trong bảng dùng ground_z+0,2m theo P1 nên hai định nghĩa được tách rõ.

## Kiểm độ nhạy cảnh báo toàn lô

| Tập box | n | Điểm trước | Điểm tại(-0,4;+0,3) | Tăng |
| --- | ---: | ---: | ---: | ---: |
| Tất cả trong50m | 219 | 30 678 | 45 707 | 48,99% |
| Tâm cách cảm biến<3m | 7 | 5 236 | 5 992 | 14,44% |
| Tâm cách cảm biến≥3m | 212 | 25 442 | 39 715 | 56,10% |

Giữ nguyên định nghĩa patch/z/capture của P1. Dấu hiệu không chỉ do các box gần cảm biến; nhóm ngoài3m vẫn có nghiệm tốt nhất(-0,4;+0,3)m. Tính toàn lô là script, không ghi thành hàng trăm lượt mở.

## Hai thử nghiệm sửa chỉ lưu local

A: dịch tất cả220box: L-XY biến mất, nhưng phát sinh L-Z Cyclist với median(base−ground_z)=0,312m (67ca ground). Không tự hạ z để hết cờ; XY làm thay vùng ước lượng ground. Chưa chấp nhận bản A.

B: dịch riêng142Car: script lo1 trả L-NONE, tổng flags cả6lô511 so516gốc. Đã kiểm toàn bộ Car chỉ đổi x/y;78box lớp khác giữ nguyên từng trường, tất cả z/yaw/kích thước/pp_id không đổi. Đây là ứng viên hẹp hơn theo phạm vi có bằng chứng trực quan; **chưa phải final_file**, chưa nhập CVAT, chưa có2box khác xác minh sau sửa hoặc QC mới.

Car ngoài50m có thể đi vào quần thể khi dịch: số Car đủ điều kiện tăng141→142. Vì vậy phải rút QC trên nhãn cuối, không tái dùng hash/mẫu gốc.

Đường dẫn local: local/minh/xy_trial/lo1_fixed.json và local/minh/xy_car_trial/lo1_fixed.json; báo cáo thử nằm cùng thư mục. Không đưa bản thử vào ket-qua hoặc ghi fixed=Y khi chưa xác minh/chấp nhận.

## Audit và ngân sách

12 dòng opened=Y của P2: 7lượt trước +2mở lại PENDING +3Car mới; lo1=7, lo2=5. Dòng Pedestrian cũ cập nhật kết luận kèm lịch sử ban đầu PENDING, dòng tái kiểm được ghi thêm để không mất chi phí mở. Truck đã chốt E4 chinh sau khi Minh xác nhận chính sách ego, cập nhật cả dòng ban đầu và dòng tái kiểm với lịch sử ban đầu PENDING. Không đếm hai sự kiện này thành hai box lỗi độc lập. Cả12dòng nay có code OK/E1–E8 và level hợp lệ; không còn mã trống.

Đã thêm dòng thay đổi sau khóa vào cuối audit_plan, giữ bảng kế hoạch gốc. Cần gộp P1/P3 trước khi xác nhận tổng thực tế≤40; phân bổ34lượt cơ sở+5phát sinh=39 chỉ đúng nếu dự phòng chưa dùng trước đó. Chưa tiêu thêm lượt kiểm bản sau sửa.

## Bàn giao

Minh đã xác nhận chính sách ego; cần duyệt thao tác đổi class Truck p26→Car, không xóa box. Hai ca PENDING đã được phân loại, không đồng nghĩa chất lượng toàn bộ lo2 được nghiệm thu. Ứng viên B cần ít nhất2box Car khác để xác minh sau sửa và QC trên bản cuối trước khi chọn Release. Lô có L-XY không đồng nghĩa phép dịch toàn lớp/toàn lô đã được nghiệm thu. Không tạo kết luận QC hoặc đáp án T7.
