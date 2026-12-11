# P2 — phần chuẩn bị và bằng chứng cho nhóm Day 25

> Cập nhật hiện hành: [P2-final-handoff.md](P2-final-handoff.md). Tổng P2 hiện14sự kiện; hai PENDING lo2 đã phân loại. Hai lượt lo5 kiểm bằng file local, chưa mở UI CVAT. Các trạng thái khác bên dưới là lịch sử.
## Việc đã làm

- Máy P2 đã có hai task gốc lo3/lo4, owner và assignee ongbin123; task/job 46/45 và 47/46. 183 và 170 cuboid, hình học/pp_id khớp nguồn; 6 frame/task và 7 camera/frame.
- Đã đọc và tái tính số liệu lo3/lo4, đối chiếu số box và chỉ số kích thước/yaw với bàn giao.
- Đã chuẩn bị 11 box T4 dành cho P2 và bảng tra 353 box gốc của lo3/lo4 trong bán kính 50 m. Đây là kế hoạch/danh sách quần thể, chưa phải nhật ký mở hoặc mẫu QC đã chấm.
- Cập nhật tại 05a7f6e: đã nhận kế hoạch, script hoàn chỉnh, batch_report, flags, prelabel_report và TEAM chốt từ P1. Chưa nhận audit T4 thực tế, bản sửa lo4/lo6, mẫu QC cuối hoặc đáp án T7.

## Kết quả đọc script cho vòng 1

lo3 có 183 box (138 Car, 38 Cyclist, 7 Pedestrian). Trong 17 Cyclist có Car gần nhất ≤8 m, 7 box lệch yaw >135° = 41,2%. Cần P3 đối chiếu camera ít nhất 2 Cyclist; chưa xác nhận L-YAW là lỗi thật.

lo4 có 170 box (135 Car, 30 Cyclist, 5 Pedestrian). Trung vị Car 3,5398 × 1,4863 × 1,2741 m; 0/135 nằm trọn Bảng 4.3; 48/135 = 35,6% E3 theo khoảng kích thước starter đã nới ±15%. Cyclist có 29/30 trong bảng, 0/30 E3 starter. Dấu hiệu phù hợp nghi vấn L-SIZE riêng Car, vẫn cần đối chiếu trực quan trước sửa.

## Bằng chứng số phục vụ TK-1 — chưa có mô tả camera/BEV

Rà thử trên 219 box lo1 trong 50 m, dịch giả định dx=-0,4 m, dy=+0,3 m, giữ nguyên yaw/kích thước/độ cao. Trung bình số điểm trong cuboid tăng **138,840 → 208,192** (+49,95%). Đây là phép tính giả lập trong bộ nhớ, chưa áp vào JSON hoặc CVAT, chưa chứng minh tâm đã đúng. Chỉ số này đếm toàn bộ điểm trong box, khác chỉ số 30,678 → 45,707 của bàn giao; không trộn hai định nghĩa hoặc ghi là đã tái lập cùng phép đo.

P2 sẽ bổ sung 1–2 mô tả từ các box trong bảng dưới: hướng lệch, phần vật bị hụt, camera/BEV đã xem, mã E7 nếu đo tâm lệch >0,3 m, mức độ và phạm vi thật sự xác nhận. Hiện không có quan sát camera/BEV của P2 để điền thay.

## Điểm yếu Day 24 đã có nguồn

Nguồn: `C:/VinUni/lab24/K5-L23-Day24-NhungAnhChang3Chan-Cuboid-Chain-Student/ket-qua/audit_log_r2.csv`, đối chiếu `member_report_v1.md`.

Audit vòng 2 có 17 dòng được mã hóa: **14 E8, 1 E4, 1 E6, 1 E5**. Cột `co_bi_script_co` của cả 17 dòng đều là `khong`; riêng E8 là **0/14** được script bắt theo nhật ký. Đây là điểm yếu về phát hiện thuộc tính che khuất trong phạm vi audit, không phải tỷ lệ lỗi trên toàn bộ dữ liệu hoặc độ chính xác so Gold.

Ví dụ đã ghi P2/MINH kiểm: L2 s01f44, box 7379, Car, E8 nhe; nhật ký nêu xe xa bị xe gần che thân, đã bật occluded 0→1 và đọc lại từ task45/job44. ID này thuộc **Day24**, không dùng làm pp_id hoặc box của Day25.

Hàm ý cho Day25: dùng script để ưu tiên ca; camera vẫn cần để kiểm che khuất và đầu/đuôi. Nhiều điểm trong box không tự chứng minh class/occluded hoặc sự tồn tại của vật đúng.

## 11 box dự kiến của P2

| Vòng | Lô | Frame:pN | pp_id nguồn | Class | Bản cần xem |
| --- | --- | --- | --- | --- | --- |
| 2 | lo1 | s01f59:p40 | 233 | Car | Gốc, BEV |
| 2 | lo1 | s03f21:p1 | 404 | Car | Gốc, BEV |
| 2 | lo1 | s03f49:p19 | 790 | Car | Gốc, BEV |
| 2 | lo1 | s03f49:p8 | 11 | Cyclist | Gốc, BEV |
| 2 | lo2 | s05f28:p4 | Không có trong nguồn | Car | Gốc |
| 2 | lo2 | s03f33:p10 | Không có trong nguồn | Pedestrian | Gốc |
| 2 | lo2 | s05f28:p26 | Không có trong nguồn | Truck | Gốc |
| 3 | lo6 | s01f56:p28 | 712 | Car | Sau sửa; đối chiếu lại pN/pp_id trên JSON cuối |
| 3 | lo6 | s03f57:p30 | 170 | Car | Sau sửa; khác box dùng sửa |
| 3 | lo5 | s01f40:p29 | 634 | Pedestrian | Gốc, chú ý vỉa hè/dốc |
| 3 | lo5 | s02f33:p11 | 186 | Car | Gốc |

**Lưu ý mới:** cả 145 box trong JSON gốc lo2 đều không có pp_id; pp_score cũng thiếu như bàn giao. Không tự chế pp_id rồi coi là có từ nguồn. P1 cần đối chiếu bằng frame + hình học/class trên task gốc, ghi mapping CVAT nếu cần; pN là chỉ số trong JSON, không phải shape ID CVAT.

Một số box có base−ground_z vượt 0,3 m theo ước lượng vòng ground; đây là cờ cần xem địa hình, không tự điền E2. Ví dụ lo5 s01f40:p29 +0,447 m và s02f33:p11 +0,395 m. Trung vị Pedestrian lo5 +0,494 m trên 10 ca có ground; cần camera/side view để phân biệt đứng vỉa hè/dốc với lỗi thật. Chưa chốt lại L-NONE hoặc sửa lô.

## Các bước phối hợp còn lại

1. P2 sang máy P1: xem lo1 tối đa 4 box, lo2 tối đa 3 box; lập audit theo quan sát thật. Chỉ việc đọc script không tốn lượt soi.
2. P3 sang máy P2: dùng task lo3/lo4 hiện có để kiểm yaw/kích thước ở vòng 2. Nếu xác nhận và sửa lo4, bàn giao lo4_fixed.json cùng log và chỉ số sau sửa.
3. P2 sang máy P3: kiểm lo5 và ít nhất 2 box khác của lo6 sau sửa; cần lo6_fixed.json hoặc task chứa đúng bản đó. Ghi kết quả thật, không dùng độ lệch bản gốc làm kết quả sau sửa.
4. P1 rút QC trên bộ nhãn cuối đủ 6 lô, seed 3TKCHANTO. P2 chấm các dòng lo3/lo4, reviewer=P2, giữ hash. Bảng tra quần thể gốc 353 box chỉ hỗ trợ tìm box; lo4 sau sửa có hash khác và có thể cần mapping pN khác.
5. P2 hoàn tất phần T1 từ kết quả nhóm, một ca đổi ý thật, đáp án T7, phiếu cá nhân và slide 4. Mỗi người tự nộp LMS.

Đây là bàn giao phần chuẩn bị P2, chưa phải kết quả mở box hoặc nghiệm thu cuối.

Công cụ kiểm hình thức QC P2 dùng trên qc.csv do nhóm rút: `python scripts/check_qc_p2.py ket-qua/qc.csv`. Công cụ chỉ đọc; kiểm reviewer P2, code/level, định dạng hash và dòng trùng. Cần chạy thêm công cụ summary gốc với data/fixed để xác minh đúng phiên bản.


## Bàn giao gộp sau kiểm tra bằng Browser Use

Đã dùng browser tích hợp của chat, không điều khiển chuột/bàn phím Windows. Giao diện task xác nhận lo3 task46/job45 và lo4 task47/job46 đều gán ongbin123, 6 frame/job, stage annotation/state new. Đã lưu hướng dẫn kiểm yaw/kích thước trong mục Task description (Annotation guide) của từng task. Không mở job để soi box, chưa tạo dòng opened=Y, chưa sửa cuboid hoặc chấm QC.

TEAM.md đã điền nhóm 3 người; số liệu chi tiết và 11 ca P2 nằm trong [P2-numeric-review.md](P2-numeric-review.md); phần TK-1 ở [P2-TK1-draft.md](P2-TK1-draft.md). Các bảng tra gốc và đo local vẫn giữ trên máy Minh. Script kiểm QC đã chia sẻ ở scripts/check_qc_p2.py.

| Việc còn lại | Người/đầu vào cần | Thực hiện ở đâu |
| --- | --- | --- |
| P2 kiểm lo1/lo2 vòng 2, đóng góp camera/BEV TK-1 | Task gốc P1 và ngân sách thực tế còn lại | Máy Vũ; tối đa 4+3 box |
| P3 kiểm lo3/lo4 vòng 2 | Hai task trên máy Minh đã sẵn sàng | Máy Minh |
| P2 xác minh lo5/lo6 vòng 3 | Task lo5 và bản lo6 sau sửa; ít nhất 2 box khác dùng sửa | Máy Văn |
| QC lo3/lo4 của P2 | qc.csv do P1 rút từ nhãn cuối, lo4_fixed.json nếu đã sửa | Máy Minh sau đồng bộ |
| Hoàn tất phiếu T1 và đối chiếu T7 | prelabel_report nhóm, kết quả cost T1, đáp án Coach | Báo cáo cá nhân P2 |

Ghi chú lịch sử lượt chuẩn bị trước 05a7f6e: khi đó chưa có kết quả nhóm trong ket-qua; hiện đã nhận đủ T1–T3 từ P1. Không đưa hướng dẫn Task description thành bằng chứng đã xem box. Sau khi có quan sát, ghi log thật rồi dùng script audit_report kiểm ngân sách. Không đặt tag lock-d25/submit-d25 cho gói chuẩn bị này.


### Quy ước MSSV sau bàn giao P1 — thay thế cách xử lý trước

Theo Coach qua P1, dùng 5 số cuối MSSV trong TEAM/tên báo cáo: P1 03173, P2 03129, P3 03058. Báo cáo Minh hiện là report/team/03129_DinhHuuMinh.md. P1 đã khôi phục labkit/git_gate.py và tests/test_final_submission.py nguyên bản đề tại 05a7f6e. Bản nới regex trước đó không còn áp dụng; không cần sửa bộ chấm.

### T4 vòng 2 theo bàn giao mới

P2 sang máy Vũ: lo1 Task40 (BEV, nghi L-XY) và lo2 Task41 (L-NONE, tìm phản chứng). Đây là ID trên CVAT máy Vũ, không phải task40/41 của localhost máy Minh. P3 sang máy Minh kiểm lo3 Task46/lo4 Task47; P1 sang máy Văn kiểm lo5/lo6. Không tạo task gốc trùng.

Chỉ mở/xem/ghi bằng chứng, không sửa tay hàng loạt. Log P2: pass=2, reviewer=P2, opened=Y, fixed=N; OK để trống level, E1–E8 cần nang/chinh/nhe. scope ghi phạm vi bằng chứng thực tế, thống nhất P1 trước khi gộp. Chưa có mô tả thật thì không tạo dòng OK/E thay người kiểm.

Lo1 từ batch_report: above_ground_pts_base=30678, best_shift_pts=45707, gain=0.49. Đây là tổng điểm nguyên, không phải số thập phân 30.678/45.707. Phép đo local trung bình tổng điểm là chỉ số khác.

Đủ kết luận cả lô theo kế hoạch khi chỉ số đủ mẫu vượt ngưỡng, lệch rõ so lô khác, và 2–3 box thực tế xác nhận cùng hướng/độ lớn. Khi 3/3 box xác nhận rõ, dừng mở thêm và gửi P1; không mặc định phải dùng hết 4 lượt. Còn lẫn lộn/không rõ thì ghi chưa đủ bằng chứng, không ép kết luận L-NONE/L-XY.


## Cập nhật mới nhất: P2 kiểm độc lập trên máy Minh

Theo yêu cầu Minh không ngồi cùng P1, đã tạo hai REVIEW-COPY lo1 task48/job47 và lo2 task49/job48 từ JSON/cvat.zip gốc; không dùng task ID40/41 ở máy Minh. Sau Minh xác nhận Coach cho phép AI xem camera/3D, AI hỗ trợ P2 đã mở đúng 4+3 box; xem 3D và cam01/03/05, không khẳng định xem hết7camera. Chi tiết mới nhất ở [P2-independent-check.md](P2-independent-check.md), thay thế trạng thái chưa mở ở các mục chuẩn bị phía trên.

ket-qua/audit_log.csv có 7 opened=Y, fixed=N; 5 cảnh báo E3 nhẹ theo cận nguyên bảng kích thước chờ Minh duyệt, 2 dòng PENDING để trống code/level. Đây là log chưa chốt, không phải 7 box đã QC đạt. Bộ đếm hiện có 7 lượt P2; phải gộp lượt P1/P3 trước khi tính ngân sách nhóm còn lại. Lo1 chưa đủ bằng chứng trực quan xác nhận L-XY; lo2 chưa đủ căn cứ kết luận cả mẫu đúng. Không chạy fix_lot hay ký Release từ kết quả này.

Kiểm độc lập P1: JSON report và 516 dòng flags khớp hoàn toàn chạy lại; 57 pytest đạt với UTF-8. T1 mới xác minh số học, thiếu3snapshot nguồn để tái lập matching. Không sửa bộ chấm Coach. Không đưa ảnh/point cloud lên Git.


## Tái kiểm mới nhất — thay thế kết luận chưa xác nhận L-XY

Đọc [P2-recheck-results.md](P2-recheck-results.md): Pedestrian lo2 p10 đã OK theo mặt vỉa hè (+0,222m<0,3m); Truck lo2 p26 còn chờ chính sách ego. Ba Car lo1 pp_id603/201/72 ở3frame xác nhận lệch footprint cùng hướng, hỗ trợ L-XY. Tổng12lượt P2 đã ghi, gồm5lượt mới; không mất7lượt trước. Có bản dịch thử chỉCar trả L-NONE ở script, chưa có kiểm sau sửa/QC nên vẫn local, fixed=N. Ticket TK-1 đã có bằng chứng cập nhật. Không áp dụng bản dịch toànlô vì phát sinh cờ L-Z Cyclist.


**Chốt sau thông tin Coach qua Minh:** ego được phép gán nhãn; lo2 p26 chuyển từ PENDING sang E4 chinh (xe con/SUV nền tảng bị gán Truck), không E6/không xóa. lo2 p10 là OK theo mặt vỉa hè; lo1 L-XY được hỗ trợ bằng3Car. Audit hiện12lượt P2, không còn code trống. Xem P2-recheck-results.md cho kết luận mới nhất; các đoạn PENDING phía trên giữ lịch sử lượt trước. Chưa đổi nhãn CVAT, chưa QC hoặc Release.
