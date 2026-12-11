# Gói thay đổi P2 để duyệt một lần

> Gói sửa đã được Minh duyệt và áp dụng. Kết quả hiện hành: [P2-applied-fixes.md](P2-applied-fixes.md), bàn giao [P2-final-handoff.md](P2-final-handoff.md). Tổng P2 hiện17sự kiện. Các trạng thái đề xuất/chờ duyệt bên dưới là lịch sử trước lần áp dụng.
Chỉ là ứng viên local, chưa ghi final_file, chưa sửa CVAT và chưa được nghiệm thu. Minh duyệt nhận xét và phạm vi này một lần trước khi nhóm chốt nhãn cuối.

| Mã | Thay đổi cụ thể | Kiểm đã thực hiện | Còn trước khi nghiệm thu |
| --- | --- | --- | --- |
| F1 | lo1:142Car dịch dx=-0,4m,dy=+0,3m; giữ78box lớp khác và mọi z/yaw/kích thước/ID. | 3Car/3frame hỗ trợ L-XY; script thử L-NONE; flags6lô516→511; kiểm đúng phạm vi trường thay đổi. | Ít nhất2Car khác sau sửa, gộp fix_log, QC nhãn cuối. Loại bản dịch toàn220box vì phát sinh L-Z Cyclist+0,312m. |
| F2 | lo2 s05f28:p26:Truck→Car, không xóa ego, không đổi hình học. | Policy ego được Minh xác nhận; camera cho nền tảng xe con/SUV. File thử chỉ đổi1trường của1box. | Duyệt class. LWH3,9243×1,8963×1,5464m cũng nằm trong khoảng Car; vẫn cần kiểm độ khớp hình học và QC, không coi đổi class là nghiệm thu cả box/lô. |
| F3a | lo5 s01f40:p29,pp_id634:xóa nhãn Pedestrian trên cây. | Camera+side thô; E6chinh. Dùng fix_lot.py --drop s01f40:p29. | Duyệt xóa; cập nhật ánh xạ pN sau xóa, không dùng mẫu/hash cũ. |
| F3b | lo5 s02f33:p11,pp_id186:occluded=True. | Camera cho hàng rào che thân dưới; thiếu trường nguồn đang thành False khi import. E8nhe. | Duyệt cờ. Không tự phóng W1,6548m để vượt cận bảng; E3 phụ vẫn giữ trong ghi chú. |

F3a/F3b nằm trong cùng ứng viên lo5:182→181box, mọi trường còn lại giống nguồn. CLI chỉ hỗ trợ phép xóa; cờ occluded thêm riêng vào JSON. Không tạo kết quả sau sửa/QC giả định. Nếu Coach bắt buộc xem UI CVAT thì hai ca lo5 còn cần xác nhận UI khi Browser hoạt động.

## SHA256 kiểm phiên bản

- F1: nguồn `2a14ca44bcce9710c139cb52ca71532448c592379e622dbd2a441d68f99809bc`; ứng viên `fef23719cd4fbee0d222a7268221c6dc5d629aa235d5b893150aa80d305c426a`; `local/minh/xy_car_trial/lo1_fixed.json`.
- F2: nguồn `43b25e4b9e50e8e388ac5ba7838e89a84c971988518a9e3dbfd66fec3634f9f2`; ứng viên `8b6b48783d37e5a7e374343145c64833f131e68cf69b05e68361b559f60b235c`; `local/minh/lo2_class_trial/lo2_fixed.json`.
- F3: nguồn `971766dc405215e9079185c62c2e1f3c1bd560b61df854c207b2e4431893e5f2`; ứng viên `52e61f5e37c9e63c3b553827d107a97de9d80d7fb6a03196e4e435a09233831d`; `local/minh/lo5_object_trial/lo5_fixed.json`.

Các file JSON local không có trong commit public. Bản ghi này chứa tham số và hash để nhóm tái tạo, không coi hash ứng viên là hash nhãn cuối đã chấp nhận.
