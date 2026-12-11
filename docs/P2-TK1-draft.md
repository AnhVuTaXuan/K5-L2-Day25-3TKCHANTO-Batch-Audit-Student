# Đóng góp P2 cho TK-1 — bản nháp chưa phải phiếu lỗi đã xác nhận

- Mã phiếu dự kiến: TK-1, theo bàn giao P1; không chiếm số phiếu chính thức khi P1 chưa tổng hợp.
- Batch: lo1.
- Mức: chờ đánh giá thực tế; chưa gán nang/chinh/nhe.
- Trạng thái: chờ bằng chứng trực quan của P2 tại máy P1.
- Kiểu nghi vấn: L-XY, có thể biểu hiện E7 trên box.
- Hiện tượng số: trên 219 box trong 50 m, phép dịch thử dx=-0,4; dy=+0,3 m tăng trung bình tổng điểm trong cuboid từ 138,840 lên 208,192 (+49,95%). Chưa áp sửa.
- Bằng chứng: docs/P2-numeric-review.md; phép đo local trong local/minh/P2_numeric_support.json. Không có dòng audit đã mở để viện dẫn ở thời điểm này.
- Ví dụ dự kiến: s01f59:p40 (pp_id 233, Car), s03f21:p1 (404, Car); hai ca bổ sung trong bảng P2.
- Phạm vi tác động: lo1 gốc 220 box, 219 trong 50 m. Số box thực sự sai chưa xác nhận, không ghi thành 220 lỗi.
- Đề nghị: kiểm BEV và vật thật qua camera; đo hướng/mức lệch trên nhiều box trước khi chọn phép dịch và phạm vi class. Sau sửa kiểm ít nhất 2 box khác, báo cáo trước/sau.
- Đã làm: chỉ đo giả thuyết và chuẩn bị danh sách; chưa sửa nhãn gốc, chưa xác minh sau sửa, chưa chọn Release/Rework.

## Điểm yếu Day24 để P1 đưa vào model_defect_report

Audit vòng 2 Day24 có 17 dòng mã hóa, gồm 14 E8; script bắt được 0/14 ca E8 theo cột audit. Ví dụ Day24 L2 s01f44, shape7379 Car, bị che thân; nhật ký ghi MINH duyệt bật occluded. Đây là phạm vi audit có chủ đích, không phải tỷ lệ lỗi của cả quần thể hay độ chính xác Gold. Cần camera cho che khuất/hướng thay vì chỉ dựa điểm trong box.

## P1 cần bổ sung trước khi đưa vào ket-qua/tickets/TK-1.md

Mô tả thật 1–2 box đã mở; mã vai thực hiện P2; dòng audit; độ lệch tâm nếu kết luận E7; mức lỗi; phạm vi được xác nhận; phép sửa thực và số box; chỉ số sau sửa; các box khác dùng xác minh. Giữ bản này là nháp cho đến khi có bằng chứng.


## Cập nhật sau tái kiểm

Các chỗ chờ bằng chứng ở bản nháp trên đã được bổ sung cho3Car ở [P2-recheck-results.md](P2-recheck-results.md). Phiếu có bằng chứng hiện tại nằm tại [ket-qua/tickets/TK-1.md](../ket-qua/tickets/TK-1.md); chưa có xác minh sau sửa hoặc Release. Biểu đồ/camera chỉ lưu local.
