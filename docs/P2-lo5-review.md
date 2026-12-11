# P2 kiểm chéo lo5

> Gói sửa đã được Minh duyệt và áp dụng. Kết quả hiện hành: [P2-applied-fixes.md](P2-applied-fixes.md), bàn giao [P2-final-handoff.md](P2-final-handoff.md). Tổng P2 hiện17sự kiện. Các trạng thái đề xuất/chờ duyệt bên dưới là lịch sử trước lần áp dụng.
Ngày 11/12/2026. P2 xem hai box nguồn bằng ảnh camera local và biểu đồ điểm thô; Browser Use báo mất kết nối nên chưa mở hai box này trên giao diện CVAT. Task50/job49 là bản sao 182 box khớp nguồn, không phải task của Văn. Ghi đúng nguồn thao tác vào audit; bảo thủ tính cả hai lần kiểm local là hai lượt trong 40, không cộng thêm một lần cho mỗi góc camera của cùng ca.

| Ca nguồn | Bằng chứng | Kết luận và đề xuất |
| --- | --- | --- |
| s01f40:p29, Pedestrian, pp_id634, ServerID8232 bản sao | Tâm chiếu cam07 khoảng (977,527), depth6,90m nằm trên thân cây. Cam07/08 cho cây và người đi xe đạp ở vị trí khác; side point cloud là một cột hẹp tiếp tục vượt đỉnh box. | E6 chinh: nhãn người trên cây, xóa riêng box ma. Không suy thành lệch z cả lô từ offset vòng nền +0,447m. |
| s02f33:p11, Car, pp_id186, ServerID8252 bản sao | Cam06/01 cho xe MPV nhỏ màu trắng phía bên kia dải phân cách, hàng rào che một phần thân dưới. JSON nguồn không có occluded; scripts/prelabel.py nạp thành False. | E8 nhe: đặt occluded=True. Có thêm E3 nhe theo cận bảng vì W=1,6548<1,7m; một dòng audit dùng E8 chính, ghi lỗi phụ trong note. Không tự tăng W cho vừa bảng. |

Đây là hai lỗi đối tượng, không phải bằng chứng xác nhận L-Z hoặc chất lượng toàn lô. Không ghi P1/P3 hoặc Minh đã trực tiếp duyệt. Chưa sửa nhãn gốc/CVAT, fixed=N. Đề xuất kết hợp lưu local/minh/lo5_object_trial/lo5_fixed.json: 182→181 box, chỉ bỏ pp_id634 và thêm occluded=True cho pp_id186; mọi trường khác giữ nguyên. Dùng scripts/fix_lot.py cho phép xóa; cờ occluded thêm riêng vì CLI không hỗ trợ thuộc tính này. Xóa box làm pN phía sau p29 trong frame s01f40 đổi số: khi gộp log/mẫu phải đối chiếu pp_id và hash phiên bản.

Hai dòng mới là pass=3 kiểm chéo bản gốc, không phải xác minh sau sửa. Nếu Coach yêu cầu bắt buộc mở qua giao diện CVAT, cần xác nhận lại đúng hai ca này và ghi chi phí mở bổ sung trước khi thao tác. Không tự vượt ngân sách.
