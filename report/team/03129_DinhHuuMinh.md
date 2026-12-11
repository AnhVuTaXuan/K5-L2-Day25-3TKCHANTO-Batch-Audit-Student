# Phiếu cá nhân Day25 — Đinh Hữu Minh

Nhóm 3TKCHANTO; vai P2; mã nộp 03129; MSSV đầy đủ 2A202603129. Bản cập nhật ngày 11/12/2026, có AI hỗ trợ theo cho phép Coach do Minh xác nhận. Chưa hoàn tất nộp cuối: còn bản sau sửa lo6, QC lo3/lo4 và đối chiếu T7. Các nhận xét trực quan dưới đây do AI thực hiện, không thay lời xác nhận Minh/P1/P3 đã trực tiếp xem.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Theo báo cáo P1, sửa pre-label tiết kiệm 60% công so vẽ mới. | s03f50: giữ7/sửa1/xóa3/thêm3; công4,4 so vẽ11; so Day24v1 là7,0 trước và4,6 sau sửa. Đã kiểm số học, chưa có snapshot để xác minh độc lập các thao tác. | Dẫn ket-qua/prelabel_report.md đúng nguồn P1; không đổi công sửa thành độ chính xác. |
| Lô của tôi ở vòng 1 | lo3 nghi L-YAW; lo4 nghi L-SIZE riêng Car. Đã tái lập báo cáo P1. | lo3:183box,38Cyclist;7/17 cặp hợp lệ lệch>135°=41,2%. lo4:170box,135Car; median LWH3,5398×1,4863×1,2741m;0/135 trong bảng,48/135 cờ E3 starter nới15%. | Camera kiểm hướng Cyclist, nhiều Car để phân biệt co nhỏ thật và cảnh báo; chưa có kết luận trực quan P3 được bàn giao. |
| Lô của tôi ở vòng 2 | lo1 có bằng chứng L-XY trên3Car/3frame; lo2 hai ca PENDING đã phân loại. | Car lo1 dịch thử(-0,4;+0,3)m khớp footprint hơn; Pedestrian lo2 s03f33:p10 OK theo vỉa hè, lệch mặt đỡ+0,2217m; s05f28:p26 E4 chinh, ego Car/SUV gán Truck. | Duyệt ứng viên sửa riêngCar và class ego; kiểm box khác sau sửa và QC từ nhãn cuối. Không xóa ego vì Coach cho phép gán nhãn. |
| Lô của tôi ở vòng 3 | lo5 có hai lỗi lẻ E6/E8. lo6 chưa xác minh sau sửa vì thiếu lo6_fixed.json. | lo5 s01f40:p29 là thân cây gán Pedestrian (E6chinh); s02f33:p11 Car bị hàng rào che nhưng occluded mặc định False (E8nhe). Đã xem camera local+điểm do Browser mất kết nối, chưa mở UI CVAT. lo6 gốc median base−ground Car+0,51785m/Cyclist+0,55467m. | Xem lo6 bản cuối trên2box khác dùng chẩn đoán; không gán kết quả bản gốc thành sau sửa. Xác nhận hai ca lo5 trên UI nếu Coach yêu cầu. |
| Một cảnh báo của script mà tôi cho là nhầm | Ring-ground lo2 s03f33:p10 không đủ kết luận E2; ca này OK theo mặt đỡ thật. | Ring4m cho+0,4807m; camera08 cho người đứng vỉa hè. 11điểm lớp đỡ median z=-1,4518m, đáy=-1,2301m, chênh+0,2217m<0,3m. | Dùng đúng mặt đứng, không mặt đường thấp hơn; không suy bác bỏ mọi E2. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Trong rà soát có AI hỗ trợ, lo5 s01f40:p29 chuyển từ ca nghi nền cao sang đề nghị bỏ box ma; chưa ghi đây là quyết định cá nhân Minh đã duyệt. | Chỉ nhìn kích thước gần người và điểm dày có thể giữ; camera07 tâm chiếu(977,527) là cây và cột điểm tiếp tục vượt đỉnh box, nên E6chinh. | Minh xác nhận nhận xét này trước khi dùng ngôi tôi khi trình bày; bản đề xuất xóa đã có local, chưa áp chính thức. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: **chưa có đáp án T7 để đối chiếu**. Trước T7, cần kiểm hướng thật lo3 và nguồn mặt đỡ trước khi kết luận L-YAW/L-Z. Bài học đã có bằng chứng: nhiều điểm trong box không bảo đảm đúng đối tượng (cây lo5); chỉ số ring-ground không tự chứng minh box treo. Khi có đáp án Coach, ghi riêng kết luận trước/đáp án/điều giữ hoặc đổi và số liệu vào slide4; không sửa diagnosis đã khóa.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?** Một box có thể E6 như cây lo5 p29; không đủ quy cả class. L-XY của lo1 có3Car ở3frame cùng hướng lệch, phép dịch thử(-0,4;+0,3)m (norm0,5m); bỏ7box trong3m quanh cảm biến, script vẫn tăng điểm footprint25442→39715 (+56,1%) trên212box. Đây là bằng chứng hệ thống kết hợp mẫu trực quan; phạm vi trực quan xác nhận là Car, không phải mọi220box.

**2. Bằng chứng giữ hay hoàn tác sau sửa?** Ứng viên lo1 dịch riêng142Car cho script L-NONE, tổng flags6lô516→511 và78box lớp khác không đổi. Bản dịch toàn220box làm xuất hiện L-Z Cyclist median+0,312m nên chưa chấp nhận. Các số là thử local, chưa nghiệm thu. Cần ít nhất2Car khác dùng chẩn đoán, ví dụ s04f15:p17/s05f39:p18, xác minh BEV/camera sau sửa rồi QC đúng hash; nếu ôm vật kém hoặc có lỗi mới thì hoàn tác. Phần P2 phải tương tự kiểm lo6 trên2box khác (dự kiến s01f56:p28/s03f57:p30) khi có bản sửa thật.

**3. Lô sau sửa chỉ còn7box đủ QC?** Chọn Hold vì ít hơn8box tối thiểu/lô. QC cả7box trong50m, bù lô khác để tổng60 nếu có đủ; nếu tổng6lô<60 thì xem hết và ghi số thật. Ghi qc_shortfall và root_cause có bằng chứng trong diagnosis.json, giải thích seed3TKCHANTO/số mẫu trong decision.md; final_file phải trỏ đúng nhãn cuối. Giữ Hold đến nộp; không sửa diagnosis đã khóa sauT7.

## Đóng góp và trạng thái bàn giao

- Task gốc lo3/lo4 trên máy Minh:46/job45 và47/job46, ongbin123; 183/170box khớp nguồn,6frame và7camera/frame.
- Báo cáo P1 và516flags khớp chạy lại đủ6lô;57test đã đạt ở lượt kiểm độc lập trước, không sửa bộ chấm.
- Audit P2 hiện14sự kiện:12pass2 lo1/lo2 +2pass3 lo5, bảo toàn lượt mở lại; tất cả fixed=N. Hai lượt lo5 là kiểm local, ghi rõ phương pháp trong log.
- Đã có TK-1 và mô tả3Car lo1. Day24 audit có14E8/17dòng mã lỗi; script không bắt14E8 này trong phạm vi mẫu đã rà, không suy thành tỷ lệ toàn bộ dữ liệu.
- Thiếu để hoàn tất: lo6_fixed +fix_log; nhãn cuối lo3/lo4 và qc.csv đúng hash; audit P1/P3 để kiểm tổng≤40; đáp ánT7. Chi tiết hiện hành và tin nhắn gửi nhóm: docs/P2-final-handoff.md.
