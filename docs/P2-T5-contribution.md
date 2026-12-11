# Đóng góp T5 của P2 cho báo cáo lỗi model

> Bảng T4 dưới đây là phần P2 trước bàn giao P3. QC mới 21box lo3/lo4 và kiểm lo6 ở [P2-QC-after-P3.md](P2-QC-after-P3.md); không trộn các bộ đếm.
P1 có thể ghép các mục dưới đây vào model_defect_report.md theo mẫu của đề. Đây là phần bằng chứng P2, không thay kết luận của P1/P3 hoặc báo cáo QC nhóm. TK-1 là L-XY lo1; TK-3 là E6 cây lo5; TK-4 là E8 che khuất lo5. Giữ TK-2 cho phần lo4 dự kiến của P3 theo phân công trước đó.

## 1. Tóm tắt

Đã xác nhận dấu hiệu lệch XY ở 3 Car lo1 tại 3 frame; gói duyệt dịch riêng 142 Car (-0,4; +0,3)m. lo2 có một ego Car/SUV bị gán Truck, đã đổi class theo policy cho phép nhãn ego do Minh xác nhận. lo5 có một cây bị gán Pedestrian và một Car thiếu cờ che khuất, đã sửa theo TK-3/TK-4. Riêng lo1 s05f39:p32 đã được duyệt hạ thêm 0,7725 m, cờ E2 hết; danh tính/class của đối tượng vẫn chưa xác nhận độc lập do camera bị che. Các sửa đổi này chưa đồng nghĩa QC hoặc Release.

## 2. Box lỗi theo class × khoảng cách × lô

Đếm **box khác nhau từng được ghi một mã lỗi chính trong mẫu P2**, khử các lượt mở lại theo (lot, frame, pN nguồn). Cự ly lấy từ nhãn gốc; class là class khi phát hiện, nên ego lo2 vẫn ở hàng Truck dù sau sửa là Car. Không đếm lỗi phụ thêm lần nữa. Không dùng số này làm tỷ lệ lỗi của quần thể hoặc độ chính xác model, vì các box được chọn có chủ đích.

| Lô | Class khi phát hiện | <15 m | 15–<30 m | 30–50 m |
| --- | --- | ---: | ---: | ---: |
| lo1 | Car | 5 | 2 | 0 |
| lo1 | Cyclist | 0 | 0 | 1 |
| lo2 | Car | 1 | 0 | 0 |
| lo2 | Truck | 1 | 0 | 0 |
| lo5 | Car | 1 | 0 | 0 |
| lo5 | Pedestrian | 1 | 0 | 0 |
| **Tổng** | | **9** | **2** | **1** |

Nguồn: audit_log.csv,17 sự kiện/14 box nguồn khác nhau;12 box từng có lỗi chính và2 box chỉ được ghi OK. Có9 dòng fixed=Y ứng với7 box lỗi nguồn khác nhau; không coi mỗi lượt mở lại là một lỗi độc lập. Năm box E3 chính chưa sửa; E3 phụ ở lo5 p11 cũng còn. Các kết luận được đối chiếu với số đo nhãn gốc, note camera/điểm và fix_log.csv.

Tổng cờ script là **516→510→509 lượt gắn cờ**, có thể nhiều cờ trên cùng một box, khác với số box lỗi trực quan trong bảng. Báo cáo sau sửa: lo1/lo2/lo5 L-NONE; lo3 L-YAW, lo4 L-SIZE, lo6 L-Z và L-YAW. Ba lô sau chưa nhận nhãn cuối mới nên vẫn dùng dữ liệu gốc. Cờ E3 starter nới cận15%, còn các nhận xét E3 trực quan dùng cận nguyên Bảng4.3; không trộn hai tiêu chí.

## 3. Nguyên nhân và giới hạn kết luận

| Vấn đề | Kết luận có bằng chứng | Cần truy vết trước khi chốt nguyên nhân gốc |
| --- | --- | --- |
| L-XY Car lo1 | Ba Car cùng hướng lệch; dịch(-0,4; +0,3)m cải thiện footprint. Bỏ7 box trong3m vẫn tăng điểm25442→39715(+56,1%) trên212 box. | Pipeline tọa độ/calibration/hậu xử lý; chưa chứng minh lỗi do cảm biến hay model. |
| Class ego lo2 | Ego được phép gán nhãn; nhãn Truck không phù hợp vật xe con/SUV đã quan sát. | Định nghĩa lớp và dữ liệu huấn luyện; policy ego là thông tin Coach qua Minh, không phải Coach đã duyệt box. |
| E6 cây lo5 | Camera và cột điểm cho cây, dù cuboid có353 điểm. | False positive của model là giả thuyết cần kiểm tập âm cây/cột; chưa có tỷ lệ toàn tập. |
| E8 lo5 | Thuộc tính nguồn thiếu; importer mặc địnhFalse dù vật bị che. | Xác định khâu model, export hay hậu xử lý làm mất thuộc tính. |

Không tự điền nguyên nhân gốc hoặc quyết định sáu lô vào diagnosis.json từ phần đóng góp này. P1 cần tổng hợp kết quả các vai và QC; Hold/Rework phải có nguyên nhân theo quy định.

## 4. So với Day24

Audit Day24 có17 dòng mã lỗi,14 là E8 và script không bắt14 ca E8 này theo log. Ví dụ s01f44, box7379 Car: vật xa bị xe gần che, đổi occluded0→1, mức nhe. Đây là thống kê trong mẫu đã rà, không phải tỷ lệ lỗi toàn bộ dữ liệu hoặc điểm Gold. Không ghép ID Day24 với pp_id Day25.

Day25 tiếp tục cho thấy điểm yếu kiểm thuộc tính che khuất: lo5 s02f33:p11. Đồng thời,353 điểm không bảo đảm box là đúng đối tượng (cây lo5), và ground-ring không tự chứng minh box treo (Pedestrian lo2 p10 đứng vỉa hè, base−mặt đỡ+0,2217m nên OK). Cần kết hợp camera, vật thật và đúng mặt đỡ.

## 5. Chưa kiểm và điều kiện tiếp tục

Chưa có bản cuối lo6 để P2 xác minh sau sửa; chưa có kết luận cuối lo3/lo4 hoặc mẫu QC đúng hash; chưa nhận audit P1/P3 để xác nhận tổng≤40; chưa có đáp ánT7. Class lo1 p32 còn chưa xác nhận độc lập. Kiểm API hai task gốc46/47 cho183/170 box, geometry/class/occluded/pp_id vẫn khớp nguồn; không suy từ đó rằng chưa ai từng xem. Không mở thêm boxT4 trong lần hoàn thiện hồ sơ này.
