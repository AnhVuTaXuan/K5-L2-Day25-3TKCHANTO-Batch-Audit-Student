# P2 tiếp nhận main d84b816 và QC hiện hành

Đã fast-forward từ30d8b9c lên d84b816, nhận bản lo6_fixed.json và mẫu QC60 box của P3. Lần này không sửa nhãn, không tạo bản vá yaw/size, không mở thêm boxT4.

## Kiểm độc lập bản sửa lo6

- Đủ192 box/6 frame; từng box chỉ đổi z đúng−0,54m. x/y/LWH/yaw/class/pp_id/score/warn/occluded và thứ tự giữ nguyên; không xóa/thêm box.
- Median đáy−ground sau sửa: Car−0,02215m trên117 box có ground; Cyclist+0,01467m trên56 box; Pedestrian+0,33315m trên5 box. Khớp bàn giao P3. Pedestrian không đủ mẫu để kết luận cả class theo ngưỡng kế hoạch.
- Chạy lại đủ6 lô:450cờ, batch_report_sau_sua.json khớp hoàn toàn main. lo6 hết L-Z, còn proxyL-YAW; không tự quay yaw từ proxy.
- Đây là kiểm số liệu độc lập, không nhận hai box UI P3 đã xem thành lượt P2. Vòng3 P2 mở hai box khác lo6 vẫn cần đối chiếu tổng ngân sách, vì main có36 lượt nhưng chưa có logP1.

## Mẫu và phạm vi QC

qc.csv khớp đúng phép rút60 box với seed3TKCHANTO trên các file hiện có:lo1/lo2/lo5/lo6 dùng fixed, lo3/lo4 dùng prelabel gốc. P2 chấm11lo3+10lo4 bằng camera nguồn, phép chiếu cuboid theo calibration và Top/Side điểm thô local. Không mô tả thành thao tác UI CVAT. Ảnh gốc giữ nguyên; ảnh chẩn đoán với trục pixel và cuboid tính từ số liệu chỉ lưu local/minh/qc_after_P3.

Hai hash P2 giữ nguyên:

- lo3:5102216d5d23b1096c1a4f179e0ddb58ac0099450f2f0d5f3b1a5861e8867a18.
- lo4:6b63f7498ed8122f182132ed554af538b7c8a3f1dc99be6a6497a6565e58f0e1.

Đây là **QC phiên bản hiện có**, chưa có xác nhận lo3/lo4 đã chốt nhãn cuối. Nếu sửa lo4 hoặc lo3 tiếp, phải rút mẫu mới và chấm lại đúng hash. Không sửa lot_sha256 để giữ nhận xét cũ.

| Lô | Đã chấm | OK | E1 | E3 | E4 | E6 | E8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lo3 | 11 | 2 | 1 | 2 | 1 | 4 | 1 |
| lo4 | 10 | 0 | 0 | 6 | 0 | 3 | 1 |

Tổng hợp gợi ý Rework cho lo3 (E6chinh4/11) và lo4 (E3chinh5/10). Đây chưa phải quyết định của nhóm: cần phân biệt lỗi model chung nhiều lô với lỗi cả lô theo README và đối chiếu toàn bộ6 lô. Không tạo diagnosis.json/decision.md thay P1 khi20 dòng lo1/lo2 chưa chấm vàlo4 chưa sửa.

## Các điểm cần P1/P3 tiếp nhận

- E1 mới:lo3 s03f45:p2 pp_id277. Camera08 thấy scooter trắng có đầu hướng trái ảnh, trong khi đầu +length của box chiếu về phải. Ghi E1chinh (>90°), kèm E8phụ do hàng rào che thân dưới. Chỉ một Cyclist thật có hướng rõ; không suy đảo yaw toàn bộ38 Cyclist hoặc bác bỏ/chốt L-YAW cả lô.
- lo3 có4E6 và1E4 trong mẫu; lo4 có3E6. E6 dựa vào vị trí chiếu camera và hình học điểm cho cây/cột/vỉa hè/đường trống, không từ số điểm ít đơn thuần.
- lo4 có6E3 trong mẫu,5mức chinh cho xe thật bị box co nhỏ cắt phần thân/mái. Một ca chỉ vi phạm nhẹ chiều rộng theo cận bảng. Không tự phóng các false positive hoặc xoay các Cyclist chưa nhận dạng chắc.
- lo3 gần cảm biến s04f59:p13 pp444 có E3nhe theo width1,6655m<1,7m; tâm không nằm trong ảnh camera nên class chưa xác nhận độc lập. lo4 s02f27:p1 có người bị cấu trúc trạm xe che; E8 đã ghi, nhưng chưa phân biệt chắc Pedestrian/Cyclist. Hai ca này không được ghi OK toàn bộ tiêu chí.
- Mọi lỗi phụ và giới hạn quan sát nằm trong note; mỗi dòng QC có một mã chính. Chưa sửa các lỗi mới sau khi rút mẫu.

## Danh sách P2 đã chấm

| Lô | Frame:box | Mã chính | Mức | Định danh |
| --- | --- | --- | --- | --- |
| lo3 | s01f33:p22 | OK | — | pp_id377 |
| lo3 | s03f14:p16 | E3 | nhe | pp_id973 |
| lo3 | s03f45:p2 | E1 | chinh | pp_id277 |
| lo3 | s03f45:p19 | E6 | chinh | pp_id203 |
| lo3 | s03f45:p36 | E6 | chinh | pp_id456 |
| lo3 | s04f59:p4 | E6 | chinh | pp_id135 |
| lo3 | s04f59:p13 | E3 | nhe | pp_id444 |
| lo3 | s05f12:p5 | OK | — | pp_id906 |
| lo3 | s05f12:p27 | E6 | chinh | pp_id171 |
| lo3 | s05f24:p7 | E8 | nhe | pp_id330 |
| lo3 | s05f24:p18 | E4 | chinh | pp_id432 |
| lo4 | s02f27:p1 | E8 | nhe | pp_id817 |
| lo4 | s02f27:p14 | E3 | nhe | pp_id6 |
| lo4 | s02f27:p23 | E6 | chinh | pp_id762 |
| lo4 | s02f27:p25 | E6 | chinh | pp_id139 |
| lo4 | s03f52:p34 | E6 | chinh | pp_id690 |
| lo4 | s04f07:p1 | E3 | chinh | pp_id120 |
| lo4 | s04f07:p6 | E3 | chinh | pp_id156 |
| lo4 | s04f07:p12 | E3 | chinh | pp_id580 |
| lo4 | s04f07:p24 | E3 | chinh | pp_id937 |
| lo4 | s05f09:p2 | E3 | chinh | pp_id513 |

## Kiểm và phần còn chờ

check_qc_p2.py và check_qc_p3.py đạt. Kiểm canonical population/valid_reviews cho40/40 dòng đã chấm hợp lệ; không trùng identity, hash/class/range khớp. P2=21, P3=19;20 dòng lo1(11)/lo2(9) còn trống. Giữ nguyên code/level/identity/hash và nhận xét P3; chỉ bỏ các cụm khai báo lặp khỏi note theo yêu cầu dùng một file chung.

Audit vẫn36 sựkiện(P2=17, P3=19), không cộng QC vào40 lượt. Năm dòng P3 còn trống mã từ bàn giao gốc, chưa tự biến thànhOK. Cần P1/P3 hoàn thiện theo quan sát thật. Chờ logP1 để tính tổng trước2 lượt T4lo6 củaP2; chờ chốt/sửa lo3/lo4,20 dòng QCP1 và đáp ánT7. Không đặt tagkhóa/nộp.
