> **Đính chính hiện hành:** xem [báo cáo bổ sung](../corrections/P2-QC-review/final/03129_DinhHuuMinh.md). QC đã đủ 60 dòng; phán quyết trong gói bổ sung là đề xuất chưa được nhóm/Coach xác nhận. Coach không công bố đáp án T7 theo Minh. Nội dung bên dưới giữ nguyên ghi chép tại bản nộp cũ để truy vết, không dùng thay trạng thái hiện hành.

# Phiếu cá nhân Day25 — Đinh Hữu Minh

Nhóm 3TKCHANTO; vai P2; mã nộp 03129; MSSV đầy đủ 2A202603129. Đã áp dụng các gói Minh duyệt F1–F4. Đã kiểm số liệu lo6 và chấm21 dòng QC lo3/lo4 trên phiên bản hiện có; còn hai lượt xem lo6 sau đối chiếu ngân sách, chốt nhãn/QC nhóm và đối chiếu T7.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Theo báo cáo P1, sửa pre-label tiết kiệm60% công so vẽ mới. | s03f50: giữ7/sửa1/xóa3/thêm3; công4,4 so vẽ11. So Day24v1:7,0 trước và4,6 sau sửa. Đã kiểm số học, chưa có snapshot để xác minh độc lập thao tác. | Dẫn prelabel_report.md đúng nguồn P1; không đổi công sửa thành độ chính xác. |
| Lô của tôi ở vòng1 | lo3 có một E1 rõ ở mẫu QC nhưng chưa chốt L-YAW cả lớp; lo4 có L-SIZE riêng Car, chưa sửa. Đã tái lập báo cáo P1/P3. | lo3:183 box,38 Cyclist;7/17 cặp hợp lệ lệch>135°=41,2%. lo4:170 box,135 Car; medianLWH3,5398×1,4863×1,2741m;0/135trong bảng,48/135cờ E3starter nới15%. | Đã có kiểm camera P3 và QC P2; cần chốt phạm vi sửa lo4, chưa xoay cả lớp Cyclist lo3 từ một ca E1. |
| Lô của tôi ở vòng2 | lo1 có bằng chứng L-XY trên3 Car/3 frame; lo2 hai ca PENDING đã phân loại. | Car lo1 dịch(-0,4; +0,3)m khớp footprint hơn. Pedestrian lo2p10 OK theo vỉa hè, +0,2217m. Ego lo2p26 E4chinh, Truck→Car theo policy được phép nhãn ego. | Đã áp sửa và kiểm hai box khác sau sửa lo1; còn QC nhãn cuối và class của p32 cần xác nhận độc lập. |
| Lô của tôi ở vòng3 | lo5 đã sửa E6/E8; đã nhận lo6_fixed của P3 và kiểm192 box chỉ hạz0,54m. P2 còn thay phần kiểm lo1 sau sửa theo yêu cầu làm độc lập. | lo5p29 là cây gán người; lo5p11 bị hàng rào che nhưng occluded=False. lo1 p32 đã hạ0,7725m, rule_base hết E2. Kiểm camera/điểm local và đồng bộ API được ghi rõ trong log. | Đã có lo6 cuối/IDchẩn đoán; chờ tổng lượtP1 trước khi mở hai box khác. P3 cóhai lượt UI riêng, không ghi là P2. Không dùng quan sát bản gốc làm kết quả sau sửa. |
| Một cảnh báo của script mà tôi cho là nhầm | Ring-ground lo2 s03f33:p10 không đủ kết luận E2; ca này OK theo mặt đỡ thật. | Ring4m cho+0,4807m, nhưng camera08 cho người đứng vỉa hè.11 điểm lớp đỡ median−1,4518m, đáy−1,2301m, chênh+0,2217m<0,3m. | Dùng đúng mặt đứng thay vì mặt đường thấp hơn; không suy bác bỏ mọi E2. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo5 s01f40:p29 chuyển từ nghi nền cao sang bỏ box ma; Minh đã duyệt phép sửa. | Box có353 điểm và kích thước gần người, nhưng camera07 tâm chiếu(977;527) là cây, cột điểm vượt đỉnh box. E6chinh. | Đã xóa pp_id634 trong file/CVAT; giữ ID nguồn trong log và dùng bảng đổi pN sau xóa. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: **chưa có đáp án T7 để đối chiếu**. Bài học đã có bằng chứng là nhiều điểm không bảo đảm đúng vật và ground-ring không thay mặt đỡ thực tế. Sau khi nhận đáp án Coach, ghi kết luận trước/đáp án/điều giữ hoặc đổi và số liệu vào slide4; không sửa diagnosis đã khóa.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?** E6 cây lo5 p29 là một lỗi đối tượng, không đủ quy cả class. L-XY lo1 có3 Car ở3 frame cùng hướng lệch; dịch(-0,4; +0,3)m, norm0,5m. Bỏ7 box trong3m quanh cảm biến, script vẫn tăng điểm footprint25442→39715(+56,1%) trên212 box. Bằng chứng trực quan xác nhận trên Car, không phải mọi220 box.

**2. Bằng chứng giữ hay hoàn tác sau sửa?** Hai box khác dùng chẩn đoán, s01f29:p2 vàs05f39:p32, tăng footprint533→951 và76→506 sau dịchXY. p32 còn E2 nên Minh duyệt hạ riêng0,7725m:z−0,1005→−0,8730m, base−nền ước lượng+0,7725m→gần0m, rule_base hết E2, điểm3D380→395. Chỉz của1 box đổi; class chưa xác nhận độc lập nên chưa coi cả box/QC đạt. Tổng cờ6 lô516→510→509 trước bàn giao lo6; sau sửa lo6 của P3 còn450cờ. Giữ hay hoàn tác phải dựa vào vật thật, hình học và lỗi mới, không chỉ script hết cờ. lo6 đã kiểm số liệu:median Car−0,02215m/Cyclist+0,01467m; hai lượt xem P2 vẫn chờ ngân sách nhóm.

**3. Nếu lô sau sửa chỉ còn7 box đủ QC?** Chọn Hold vì dưới8 box tối thiểu/lô. QC cả7 box trong50m, bù lô khác để tổng60 nếu có đủ; nếu tổng6 lô<60 thì xem hết và ghi số thật. Ghi qc_shortfall và root_cause có bằng chứng trong diagnosis.json, giải thích seed3TKCHANTO / số mẫu trong decision.md; final_file trỏ đúng nhãn cuối. Giữ Hold đến nộp, không sửa diagnosis đã khóa sauT7.

## Bàn giao

- Task gốc lo3/lo4:46/job45 và47/job46, ongbin123. Kiểm API ở lượt trước cho183/170 box,6 frame/task; hình học, class, occluded, pp_id khớp nguồn.
- Báo cáo P1 và516 flags tái lập khớp trước sửa;57 test nguyên bản đã đạt ở lượt kiểm gói trước. Checkpoint audit hiện đạt cấu trúc, không đồng nghĩa hoàn tất QC hoặc nghiệm thu nội dung nhóm.
- Audit P2 có17 sự kiện/14 box nguồn khác nhau;9 dòng fixedY cho7 box lỗi nguồn, bao gồm lượt mở lại. Không mở thêm box trong lần hoàn thiện hồ sơ này.
- T5:TK-1(L-XY lo1), TK-3(E6 cây lo5), TK-4(E8 lo5). Bảng class×cự ly×lô và số liệu Day24 ở docs/P2-T5-contribution.md; Day24 có14E8/17 dòng lỗi trong mẫu audit, không suy thành tỷ lệ toàn bộ dữ liệu.
- Đã nhận lo6_fixed và fix_log/IDchẩn đoán P3. Còn ngân sách P1 cho hai lượt lo6 P2; chốt nhãn lo3/lo4 và20QC P1; năm mã audit P3 chưa chốt; đáp ánT7. Tin nhắn mới nhất ở docs/P2-final-handoff.md.

## QC sau khi nhận main P3

Đã chấm11lo3+10lo4 trên mẫu hiện có, đúngseed/hash vàkhông thêm lượtT4. lo3:2OK,1E1,2E3,1E4,4E6,1E8; lo4:6E3,3E6,1E8. E1lo3s03f45:p2 pp277 có scooter trắng nhìn rõ đầu, trái chiều đầu+length của box; không từ mộtca suy xoay toàn bộ Cyclist. Các note có lỗi phụ/giới hạnclass. QC lo3/lo4 chưa thay cho chốt nhãn cuối, nếu sửa tiếp phải rút/chấm lại. Tổng nhóm40/60 dòng hợp lệ, còn20 dònglo1/lo2. Audit36 lượt, chưa cóP1 vàcòn5 dòng P3trốngmã; không nhận17 lượt P2 làtổngnhóm. Chi tiết docs/P2-QC-after-P3.md; T7 vẫn chờđáp án thật.
