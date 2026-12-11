# P2 — kiểm tra độc lập trên máy Minh

> Cập nhật hiện hành: [P2-final-handoff.md](P2-final-handoff.md). Tổng P2 hiện14sự kiện; hai PENDING lo2 đã phân loại. Hai lượt lo5 kiểm bằng file local, chưa mở UI CVAT. Các trạng thái khác bên dưới là lịch sử.
> Đây là biên bản lượt đầu. Kết quả tái kiểm mới nhất ở [P2-recheck-results.md](P2-recheck-results.md): Pedestrian đã OK, L-XY có bằng chứng3Car; chỉ Truck còn chờ chính sách ego. Tổng lượt P2 hiện12.

## Phạm vi và người thực hiện

Minh yêu cầu tiếp tục độc lập trên máy hiện tại; sau đó xác nhận Coach đã cho phép AI xem camera/3D trong CVAT. Người thao tác thực là AI hỗ trợ P2 bằng Browser Use. Không ghi Minh/P1/P3 đã trực tiếp xác nhận các ca này. Giữ các kết luận ở trạng thái chờ Minh duyệt.

Tạo bản sao kiểm riêng từ dữ liệu gốc đã xác thực checksum, không xuất từ task trên máy Vũ nên không bao gồm sửa tay chưa push của Vũ:

| Lô | Task/job bản sao máy Minh | Box | Camera/frame |
| --- | --- | ---: | ---: |
| lo1 | 48/47 — D25-3TKCHANTO-lo1-P2-REVIEW-COPY | 220 | 7 |
| lo2 | 49/48 — D25-3TKCHANTO-lo2-P2-REVIEW-COPY | 145 | 7 |

Đã đối chiếu toàn bộ hình học/class/frame nguồn với annotation của bản sao ngay sau nạp. lo2 không có pp_id nguồn: đã lập mapping từng box bằng frame/class/toàn bộ 16 giá trị cuboid, không tự tạo pp_id. Mapping ở local/minh/P2_review_shape_map.csv. Các ServerID ở đây chỉ dùng trên bản sao máy Minh, không phải ID trên máy Vũ.

## Kiểm kết quả P1

Tại commit 88630f3, chạy lại src/batch_checks.py trên đủ 6 lô. Nội dung JSON batch_report và từng dòng flags đều khớp hoàn toàn bản P1, gồm 516 dòng flags. SHA256 của batch_report gốc: 8d3b51d082c9d639ed1894d5e5bfda88d3570cc9dc8ce24a55015a00266d9cc9.

Lô có cờ: lo1 L-XY; lo3 L-YAW; lo4 L-SIZE; lo6 L-Z và L-YAW. lo2/lo5 L-NONE theo script. Điều này xác nhận khả năng tái lập, không xác nhận các cờ đều đúng thực tế.

Bộ test: 57 passed với `PYTHONUTF8=1` và `python -m pytest tests -q --tb=short`. Lần chạy ban đầu thiếu pytest và gặp lỗi encoding tiến trình con Windows; đã xử lý trong venv/biến môi trường, không sửa bộ chấm để làm test qua.

T1 chỉ kiểm được số học: 0,3×3 + 3 + 0,5×1 = 4,4; 1−4,4/11 = 60%. Ba snapshot t1_pre.csv/t1_final.csv/day24_v1.csv chưa có trên máy Minh, nên chưa tái lập độc lập matching/cost và nhận định camera T1 của P1.

## Lượt mở vòng 2

Đã cô lập đúng từng box qua ServerID/pp_id, xem Top/Side/Front và các camera đang hiển thị cam01/03/05. Không khẳng định đã đối chiếu cả 7 camera. Không sửa annotation, không bấm Finish job. Bộ lọc/độ trong suốt chỉ là thao tác hiển thị.

Đã dùng 7 lượt: lo1 4, lo2 3. Mỗi box chỉ tính 1 phiên kiểm liên tục dù đổi góc; các lượt mở lại ở phiên khác phải ghi thêm. Không mở thêm ngoài 7 box này trong lượt vòng 2.

| Lô/frame:pN | Kết quả tạm theo tiêu chí được kiểm | Giới hạn |
| --- | --- | --- |
| lo1 s01f59:p40, pp_id233 | E3 nhe: W1,6316 < cận1,7m Car | Chưa ghép chắc vật trên camera; L-XY chưa đủ bằng chứng trực quan |
| lo1 s03f49:p8, pp_id11 | E3 nhe: L1,5286 < cận1,6m Cyclist | Xa44,5m, ít điểm; chưa kết luận E7/yaw |
| lo1 s03f21:p1, pp_id404 | E3 nhe: L3,7501 <3,8 và W1,6108 <1,7m | Cụm điểm tối/khó đối chiếu chắc với camera |
| lo1 s03f49:p19, pp_id790 | E3 nhe: W1,6684 <1,7m | Chưa đo được tâm lệch >0,3m để ghi E7 |
| lo2 s05f28:p4, ServerID8142 | E3 nhe: H2,2368 >2,1m | E2 từ ground ring chưa xác nhận địa hình |
| lo2 s05f28:p26, ServerID8164 | Chưa kết luận | LWH trong bảng Truck, chưa ghép chắc vật thật/class; không tự ghi OK |
| lo2 s03f33:p10, ServerID8114 | Chưa kết luận | Offset ring +0,4807m nhưng cần xác định nền/vỉa hè, chưa tự ghi E2 |

Năm E3 ở đây dùng cận nguyên Bảng4.3 theo README, trong khi rule_size starter/P1 dùng khoảng nới15%. Đây là cảnh báo thông số/mức nhỏ chờ người dùng duyệt, không xác nhận hình học toàn vật hoặc kết luận lỗi cả lô. Không lấy 4 E3 có chủ đích trên lo1 làm tỷ lệ E3 quần thể hoặc tự kết luận L-SIZE.

ket-qua/audit_log.csv ghi đủ 7 opened=Y. Hai dòng chưa kết luận cố ý để code/level trống và note PENDING để ngân sách không bị bỏ sót; chưa đạt yêu cầu log cuối của nhóm với mọi code OK/E. Không tự biến khoảng trống thành OK. Minh cần duyệt cách gán E3 theo bảng và xử lý hai ca PENDING trước khi chốt.

## Quyết định hiện tại

Lo1: dấu hiệu script L-XY tái lập, nhưng chưa đủ xác nhận trực quan 2–3 ca cùng hướng/mức lệch. Chưa chạy sửa cả lô. Lo2: script L-NONE tái lập, chưa đủ căn cứ tuyên bố mọi box mẫu đều OK; có một thông số kích thước ngoài bảng và hai ca cần làm rõ.

Vòng3/QC chưa làm: cần bản sau sửa và QC mẫu cuối. Nhãn gốc/bản sao đều chưa áp biến đổi. Không ghi Release/Rework thay nhóm và chưa đặt tag khóa/nộp.


**Chốt sau thông tin Coach qua Minh:** ego được phép gán nhãn; lo2 p26 chuyển từ PENDING sang E4 chinh (xe con/SUV nền tảng bị gán Truck), không E6/không xóa. lo2 p10 là OK theo mặt vỉa hè; lo1 L-XY được hỗ trợ bằng3Car. Audit hiện12lượt P2, không còn code trống. Xem P2-recheck-results.md cho kết luận mới nhất; các đoạn PENDING phía trên giữ lịch sử lượt trước. Chưa đổi nhãn CVAT, chưa QC hoặc Release.
