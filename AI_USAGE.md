# Sử dụng AI trong bài Lab25

AI hỗ trợ phần P2: thiết lập CVAT, tái lập script nhóm, xem camera/điểm và đo hình học, đề xuất/sửa nhãn, kiểm đọc lại và soạn hồ sơ. Minh xác nhận Coach cho phép xem camera/3D và đã duyệt cụ thể gói sửa lo1/lo2/lo5 trước khi áp dụng. Reviewer P2 trong hồ sơ là vai phụ trách; các quan sát do công cụ thực hiện, không phải xác nhận rằng Minh/P1/P3 đã trực tiếp mở từng box. Phương pháp và phiên bản kiểm được ghi trong audit/biên bản, không lặp khai báo tại từng file.

Theo RULES.md, nhóm cần ghi cách kiểm lại quy tắc được gợi ý: đối chiếu báo cáo P1 với lần chạy độc lập đủ6lô, so từng trường nguồn/cuối theo đúng phạm vi được duyệt, đọc lại toàn bộ annotation từ CVAT qua API, kiểm camera cùng điểm thô trên box khác sau sửa và chạy bộtest nguyên bản. Đếm đầy đủ lượt kiểm; kết quả script và đọc API không thay cho QC hoặc đáp ánT7. Ảnh,điểmLiDAR và thông tin đăng nhập chỉ lưu local,không commit lên fork.
