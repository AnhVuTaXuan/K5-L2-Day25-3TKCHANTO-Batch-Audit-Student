# Bàn giao P3 — Văn 03058

Ngày11/12/2026. AI thực hiện theo uỷ quyền P3; xem AI_USAGE.md. Không có ảnh hoặc dữ liệu thô trong phần bàn giao public.

## Sửa lo6 đã thực hiện và kiểm chứng

- Tệp: `ket-qua/lo6_fixed.json`,192box/6frame; chỉ z của từng box giảm0,54m. Không đổi x/y/LWH/yaw/class/pp_id/score/warn/occluded, không xoá box.
- Lệnh: `python scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.54`.
- Task gốc giữ nguyên: [2829797](https://app.cvat.ai/tasks/2829797). Task bản sửa riêng: [D25-3TKCHANTO-lo6-fixed — 2830649](https://app.cvat.ai/tasks/2830649); [job4818338](https://app.cvat.ai/tasks/2830649/jobs/4818338).
- Đã xuất lại annotation không kèm media từ task sửa:192box khớp frame/pp_id/class/hình học và thuộc tính; số xuất Datumaro làm tròn2chữ số nên chênh tối đa0,005 so file4chữ số. Không đổi file cuối để chạy theo số làm tròn của bản xuất.
- Hash QC của frames lo6 cuối: `93cff71df469b5c236d586f208745b259965113033fc3a2fd4304524df4e2c5c`.

| Class | Ground hợp lệ | Median đáy−ground trước (m) | Sau (m) | Số vượt trị tuyệt đối0,3m trước→sau |
| --- | ---: | ---: | ---: | ---: |
| Car |117|+0,51785|−0,02215|91→39|
| Cyclist |56|+0,55467|+0,01467|40→35|
| Pedestrian |5|+0,87315|+0,33315|4→4|

Pedestrian chỉ5box, không đủ mẫu cho kết luận cả class theo ngưỡng kế hoạch. Các số đếm E2 là theo ring P05, cần mặt đỡ thật để chấm từng vật. Không gọi mọi box đạt chỉ vì median đã gần0.

Hai box KHÁC với mẫu chẩn đoán s01f43:p2/p20/p22 được chọn theo phép đo gần/vừa, rồi mở UI CVAT Top/Side/Front và xác nhận pp_id:

| Box sau sửa | Class / pp_id | Đáy−ground trước→sau (m) | Điểm trong3D trước→sau |
| --- | --- | --- | --- |
| s01f56:p6 | Cyclist /918 |+0,60937→+0,06937|196→202|
| s05f41:p7 | Car /500 |+0,56733→+0,02733|2381→2780|

Hai box là kiểm chứng có chủ đích, không phải mẫu ngẫu nhiên đại diện độ chính xác cả lô. Code E2/fixedY trong log hai lượt này ghi lỗi ĐÃ sửa, không phải lỗi E2 còn lại. Car pp500 vẫn có W≈1,67m<cận1,7m.

Đã chạy lại script hiện hành của P1 trên6lô với nhãn cuối hiện có:450cờ so509trước phép sửa P3; lo6 hết L-Z nhưng vẫn L-YAW proxy10/27=37,0%. Không xoay yaw. Báo cáo mới nằm ở `ket-qua/batch_report_sau_sua.json`; giữ `batch_report.json` và `flags.csv` gốc.

## T4 và T5 phần P3

- Vòng1: đối chiếu báo cáo lo5/lo6 với phép đo độc lập. Bản lo5 cuối của P2 có181box, khác bản gốc182box.
- Vòng2: kiểm4box lo3 (2Cyclist ở2frame cùng đủ7camera +2Car) và4Car lo4, bằng camera/điểm local có phép chiếu calibration; không mở task gốc trên máy Minh. lo3 chưa đủ chứng cứ kết luận E1/L-YAW hoặc khẳng định xe đi làn ngược; một ứng viên bị cây/bụi che, một Cyclist bị cột/cây che. Không sửa yaw từ cảnh báo.
- lo4: `ket-qua/tickets/TK-2.md` đã có số liệu135Car so30Cyclist và ví dụ trực quan s04f27:p7. p12/p9 gần ego, p11 bị hàng rào che; không bịa4ví dụ camera rõ. Chưa sửa lo4.
- Vòng3: xem2box khác lo1_fixed là s01f29:p10/pp268 vàs01f59:p14/pp870, cùng2box lo2_fixed theo gợi ý ban đầu s05f28:p13/s01f44:p8, bằng dữ liệu local. Hai box lo1 có nghi vấn E6/E4 nên không báo “2Car nghiệm thu đạt”. Phép dịch không giải quyết sai đối tượng/class.
- Nếu Coach bắt buộc ngồi task gốc CVAT trên máy Minh/Vũ, các phần local này **chưa thay thế được yêu cầu đó**. Không mở lại hàng loạt vì cần ngân sách thật của nhóm và quyền truy cập các task gốc. Không tạo bản sao task gốc trên máy khác để giả là đã đổi vòng.

## QC phần P3 đã chấm

- Lệnh rút mẫu: `python scripts/qc_sample.py draw data --group 3TKCHANTO --fixed ket-qua --out local/qc_P3_current.csv`.
- Mẫu gốc60dòng được chép sang `ket-qua/qc.csv`; P3 chấm9lo5+10lo6=19dòng,41dòng vai khác chưa chấm. Các dòng P3 dùng đúng lo5_fixed/lo6_fixed và giữ hash/identity của mẫu gốc.
- Phương pháp: camera gốc, điểm thô Top/Side/Front local và box cuối chiếu bằng calibration; không ghi đây là19lượt mở UI CVAT. Không cộng QC vào audit40.
- `python scripts/check_qc_p3.py ket-qua/qc.csv`: đạt reviewer/mã/mức/định dạng,9lo5 và10lo6.
- Đã kiểm riêng bằng `labkit.qc_contract.population/valid_reviews`:19/19dòng có class/ID/range/hash đúng nhãn cuối, không trùng; OK trống level và mã E có level hợp lệ. Reviewer đúng P3. Các nhận định đối tượng/class là chấm của AI và cần đối chiếu khi nhóm nghiệm thu.

| Lô | Đã chấm | OK | E6 | E8 | E4 | E3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| lo5 |9|1|4|4|0|0|
| lo6 |10|2|5|1|1|1|

Các ca E6 có camera cho thấy cây/bụi thay vì vật ở vị trí box; không suy E6 chỉ từ ít điểm. Ca occlusion có vật thật nhưng bị xe/hàng rào/cây che và thuộc tính False. E3 lo6 s01f56:p30 theo Bảng4.3 nguyên, khác ngưỡng starter đã nới15%.

Summary tự động gợi ý Rework vì E6 lặp4/9 và5/10, **chưa phải quyết định cuối**. README yêu cầu phân biệt lỗi model chung nhiều lô với lỗi cả lô được cài; cần P1 đối chiếu6lô và các nhận định camera trước khi chọn Release/Hold/Rework. Chưa tạo diagnosis.json/decision.md thay nhóm.

lo3/lo4 chưa chốt nhãn cuối: nếu tiếp tục sửa phải rút mẫu mới ra tệp khác và kiểm lại. Có thể chuyển19nhận xét P3 sang mẫu mới chỉ khi identity,class,hash vẫn khớp; không sửa lot_sha256 bằng tay.

## Ngân sách, báo cáo và việc còn chờ

- `audit_log.csv` hiện36lượt:17P2 và19P3. Giữ nguyên lịch sử P2. P3 gồm5lượt chẩn đoán bổ sung lo5/lo6,2lượt UI xác minh lo6,12lượt local cho nhiệm vụ T4 còn lại. Chưa có logP1 nên chưa kết luận tổng thật nhóm≤40.
- `audit_plan.md` đã thêm thay đổi sau khoá với phương pháp/thời gian và giới hạn ngân sách; không sửa kế hoạch gốc. `fix_log.csv` thêm1phép dz lo6 trên192box.
- Báo cáo đúng tên: `report/team/03058_TranAnhVan.md`, đủ6dòng và3Exit ticket có số liệu. T1 ghi đúng nguồn P1; câu tự đối chiếu T7 ghi chưa có đáp án, không bịa kết quả Coach.
- Còn chờ: đáp án CoachT7; xác nhận Coach chấp nhận kiểm local thay yêu cầu CVAT task gốc; logP1 và tổng ngân sách; nhãn cuối lo3/lo4 và41dòng QC của các vai khác; quyết định/slide/tag do P1 phụ trách. Lần commit/push P3 này chỉ bàn giao phần đã làm để P1 tiếp nhận; không đặt tag lock-d25/submit-d25 thay P1.
