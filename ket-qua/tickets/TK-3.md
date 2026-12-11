# TK-3 · Thân cây bị gán Pedestrian trong lo5

- **Mã:** TK-3.
- **Batch:** lo5.
- **Mức:** chinh.
- **Trạng thái:** mở; nhóm đã sửa, chờ phản hồi Coach và QC nhãn cuối.
- **Kiểu:** E6, box ma; chưa có bằng chứng cho lỗi lặp cả lớp.
- **Hiện tượng:** một box Pedestrian ở cự ly 7,031 m bao thân cây. Có 353 điểm trong cuboid nên quy tắc ít điểm không phát hiện đúng vấn đề này.
- **Bằng chứng:** audit_log.csv, P2/pass3, s01f40:p29 (ID nguồn), pp_id634; docs/P2-lo5-review.md và docs/P2-applied-fixes.md. Tâm chiếu camera07 khoảng (977;527), độ sâu 6,90 m, nằm trên thân cây; cột điểm tiếp tục vượt đỉnh box. Camera08 hỗ trợ phân biệt cây với người đi xe đạp ở vị trí khác. Không đính kèm ảnh.
- **Ví dụ:** lo5 s01f40:p29 nguồn, Pedestrian, pp_id634; ServerID8232 trên bản sao task50/job49 máy P2, đã xóa.
- **Tác động:** xác nhận một false positive Pedestrian ở gần. Không suy thành tỷ lệ lỗi cả 10 Pedestrian gốc hoặc toàn bộ model. `rule_points` trả rỗng ở ca này vì có nhiều hơn 5 điểm; cờ E2 của starter không thay cho nhận dạng cây.
- **Đề nghị:** bổ sung mẫu âm cây/cột, đánh giá false positive theo class và cự ly, đối chiếu camera và hình dạng 3D; không chỉ dựa vào số điểm trong box.
- **Đã làm:** Minh duyệt xóa riêng box qua fix_lot.py; lo5_fixed.json giảm 182→181 box và bản sao CVAT khớp. pN sau p29 trong frame s01f40 đổi số, các frame khác giữ nguyên. Mọi box khác và hình học được giữ nguyên, ngoài thao tác occluded riêng ở TK-4. Chưa QC hoặc Release.
