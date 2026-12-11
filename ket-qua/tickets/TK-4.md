# TK-4 · Car bị che nhưng thiếu cờ occluded trong lo5

- **Mã:** TK-4.
- **Batch:** lo5.
- **Mức:** nhe.
- **Trạng thái:** mở; nhóm đã sửa cờ, chờ phản hồi Coach và QC nhãn cuối.
- **Kiểu:** E8; lỗi thuộc tính của một đối tượng, chưa chứng minh lỗi cả lớp.
- **Hiện tượng:** một Car ở cự ly 7,235 m bị hàng rào dải phân cách che một phần thân dưới, nhưng JSON không có trường occluded và công cụ import chuyển thành False.
- **Bằng chứng:** audit_log.csv, P2/pass3, s02f33:p11, pp_id186; camera06/01 cho MPV nhỏ màu trắng phía bên kia dải phân cách. scripts/prelabel.py dùng bool(box.get('occluded')); thiếu trường trở thành False. Quy tắc hiện tại không kiểm E8.
- **Ví dụ:** lo5 s02f33:p11, Car, pp_id186; ServerID8252 trên bản sao task50/job49 máy P2. Cuboid có 2.099 điểm; số điểm cao không xác nhận thuộc tính che khuất là đúng.
- **Tác động:** đã xác nhận một ca cờ che khuất sai. Không suy mọi giá trị False là sai hoặc quy về cả lô. Còn E3 phụ theo cận nguyên Bảng 4.3 vì W=1,6548 m<1,7 m; ghi riêng, chưa tự phóng chiều rộng.
- **Đề nghị:** đánh giá thuộc tính occluded từ camera, kiểm riêng giá trị thiếu và False, bổ sung các trường hợp hàng rào/xe gần che thân dưới vào kiểm định model hoặc bước hậu xử lý. Cần truy vết pipeline trước khi kết luận nguồn gây thiếu cờ.
- **Đã làm:** Minh duyệt đặt occluded=True trong lo5_fixed.json và bản sao CVAT; chỉ đổi cờ của pp_id186, không đổi class, hình học, score hoặc ID. Đọc lại qua API khớp file. Chưa QC hoặc Release.
