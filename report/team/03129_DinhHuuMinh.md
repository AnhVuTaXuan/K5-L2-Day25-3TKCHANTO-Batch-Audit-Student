# Phiếu cá nhân Day25 — Đinh Hữu Minh

Nhóm 3TKCHANTO; vai P2; mã nộp 03129; MSSV đầy đủ 2A202603129. Bản cập nhật ngày 11/12/2026. Minh đã duyệt gói sửa lo1/lo2/lo5 và hạ riêngp32;đã áp dụng và kiểm lại. Chưa hoàn tất nộp cuối: còn bản sau sửa lo6, QC lo3/lo4 và đối chiếu T7.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Theo báo cáo P1, sửa pre-label tiết kiệm 60% công so vẽ mới. | s03f50: giữ7/sửa1/xóa3/thêm3; công4,4 so vẽ11; so Day24v1 là7,0 trước và4,6 sau sửa. Đã kiểm số học, chưa có snapshot để xác minh độc lập các thao tác. | Dẫn ket-qua/prelabel_report.md đúng nguồn P1; không đổi công sửa thành độ chính xác. |
| Lô của tôi ở vòng 1 | lo3 nghi L-YAW; lo4 nghi L-SIZE riêng Car. Đã tái lập báo cáo P1. | lo3:183box,38Cyclist;7/17 cặp hợp lệ lệch>135°=41,2%. lo4:170box,135Car; median LWH3,5398×1,4863×1,2741m;0/135 trong bảng,48/135 cờ E3 starter nới15%. | Camera kiểm hướng Cyclist, nhiều Car để phân biệt co nhỏ thật và cảnh báo; chưa có kết luận trực quan P3 được bàn giao. |
| Lô của tôi ở vòng 2 | lo1 có bằng chứng L-XY trên3Car/3frame; lo2 hai ca PENDING đã phân loại. | Car lo1 dịch thử(-0,4;+0,3)m khớp footprint hơn; Pedestrian lo2 s03f33:p10 OK theo vỉa hè, lệch mặt đỡ+0,2217m; s05f28:p26 E4 chinh, ego Car/SUV gán Truck. | Đã áp dịch riêngCar và class ego; đã kiểm2box khác sau sửa lo1, còn QC nhãn cuối. Không xóa ego vì Coach cho phép gán nhãn. |
| Lô của tôi ở vòng 3 | lo5 đã sửa E6/E8;lo1 đã kiểm2box khác sau sửa vàhạ riêngp32,hếtcờE2;classp32 vẫn cần xác nhận. lo6 thiếu lo6_fixed.json nên chưa xác minh. | lo5 s01f40:p29 là thân cây gán Pedestrian (E6chinh); s02f33:p11 Car bị hàng rào che nhưng occluded mặc định False (E8nhe). Đã xem camera local+điểm do Browser mất kết nối, chưa mở UI CVAT. lo6 gốc median base−ground Car+0,51785m/Cyclist+0,55467m. | Xem lo6 bản cuối trên2box khác dùng chẩn đoán; không gán kết quả bản gốc thành sau sửa. Xác nhận hai ca lo5 trên UI nếu Coach yêu cầu. |
| Một cảnh báo của script mà tôi cho là nhầm | Ring-ground lo2 s03f33:p10 không đủ kết luận E2; ca này OK theo mặt đỡ thật. | Ring4m cho+0,4807m; camera08 cho người đứng vỉa hè. 11điểm lớp đỡ median z=-1,4518m, đáy=-1,2301m, chênh+0,2217m<0,3m. | Dùng đúng mặt đứng, không mặt đường thấp hơn; không suy bác bỏ mọi E2. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo5 s01f40:p29 chuyển từ ca nghi nền cao sang bỏ box ma; Minh đã duyệt phép sửa. | Chỉ nhìn kích thước gần người và điểm dày có thể giữ; camera07 tâm chiếu(977,527) là cây và cột điểm tiếp tục vượt đỉnh box, nên E6chinh. | Đã bỏ box trong lo5_fixed.json và bản sao CVAT; giữ ID nguồn trong log, đổi pN sau xóa theo bảng đối chiếu. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: **chưa có đáp án T7 để đối chiếu**. Trước T7, cần kiểm hướng thật lo3 và nguồn mặt đỡ trước khi kết luận L-YAW/L-Z. Bài học đã có bằng chứng: nhiều điểm trong box không bảo đảm đúng đối tượng (cây lo5); chỉ số ring-ground không tự chứng minh box treo. Khi có đáp án Coach, ghi riêng kết luận trước/đáp án/điều giữ hoặc đổi và số liệu vào slide4; không sửa diagnosis đã khóa.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?** Một box có thể E6 như cây lo5 p29; không đủ quy cả class. L-XY của lo1 có3Car ở3frame cùng hướng lệch, phép dịch thử(-0,4;+0,3)m (norm0,5m); bỏ7box trong3m quanh cảm biến, script vẫn tăng điểm footprint25442→39715 (+56,1%) trên212box. Đây là bằng chứng hệ thống kết hợp mẫu trực quan; phạm vi trực quan xác nhận là Car, không phải mọi220box.

**2. Bằng chứng giữ hay hoàn tác sau sửa?** Dịch142Car lo1 cho script L-NONE;hai box khác s01f29:p2/s05f39:p32 tăng footprint533→951,76→506. Ca p32 ban đầu còn E2;Minh sau đó duyệt hạ riêng0,7725m,z−0,1005→−0,8730m. Độ lệch đáy với nềnước lượng+0,7725m→gần0m,rule_base hếtE2,điểm3D380→395. Chỉ z của1box đổi;class chưa xác nhận độc lập do che khuất nên chưa kết luận cảbox/QCđạt. Tổngflags6lô516→510→509. Giữ hay hoàn tác dựa trên hìnhhọc,vật thật và lỗimới,không chỉ việc script hếtcờ. Lo6 vẫn cần2box khác trên file sửa thật.

**3. Lô sau sửa chỉ còn7box đủ QC?** Chọn Hold vì ít hơn8box tối thiểu/lô. QC cả7box trong50m, bù lô khác để tổng60 nếu có đủ; nếu tổng6lô<60 thì xem hết và ghi số thật. Ghi qc_shortfall và root_cause có bằng chứng trong diagnosis.json, giải thích seed3TKCHANTO/số mẫu trong decision.md; final_file phải trỏ đúng nhãn cuối. Giữ Hold đến nộp; không sửa diagnosis đã khóa sauT7.

## Đóng góp và trạng thái bàn giao

- Task gốc lo3/lo4 trên máy Minh:46/job45 và47/job46, ongbin123; 183/170box khớp nguồn,6frame và7camera/frame.
- Báo cáo P1 và516flags khớp chạy lại đủ6lô;57test đã đạt ở lượt kiểm độc lập trước, không sửa bộ chấm.
- Audit P2 hiện17sự kiện:12pass2 lo1/lo2 +2pass3 lo5 +3pass3 lo1 sau sửa;9dòng fixed=Y cho lỗi chính đã xử lý(kể cả lượt mở lại). Kiểm local/API được ghi rõ trong log; chưa có QC.
- Đã có TK-1 và mô tả3Car lo1. Day24 audit có14E8/17dòng mã lỗi; script không bắt14E8 này trong phạm vi mẫu đã rà, không suy thành tỷ lệ toàn bộ dữ liệu.
- Thiếu để hoàn tất: lo6_fixed +fix_log phần nhóm; nhãn cuối lo3/lo4 và qc.csv đúng hash; audit P1/P3 để kiểm tổng≤40; đáp ánT7. Chi tiết hiện hành và tin nhắn gửi nhóm: docs/P2-final-handoff.md.
