# Phiếu cá nhân · Day 25 · P2

- Nhóm: 3TKCHANTO. Thành viên: Đinh Hữu Minh. MSSV đầy đủ: 2A202603129; mã nộp bài theo TEAM/Coach: 03129. Mã vai: P2.
- Phần việc: giữ task gốc lo3–lo4; đọc script lo3–lo4 ở vòng 1; mở lo1–lo2 ở vòng 2; xác minh lo5–lo6 ở vòng 3; QC lo3–lo4; đóng góp TK-1 và điểm yếu Day 24.
- **Trạng thái: bản nháp T4, chưa đủ điều kiện nộp cuối.** Đã nhận bản chốt P1 (commit 05a7f6e): kế hoạch, script, batch_report, flags và kết quả T1. TEAM dùng 5 số cuối MSSV; bộ kiểm git_gate/tests giữ nguyên bản đề. Các số liệu bên dưới phân biệt rõ báo cáo P1, phép đo local và quan sát chưa thực hiện. Đã có12lượt AI hỗ trợ P2 trên bản sao local: Pedestrian lo2 đã OK theo vỉa hè, L-XY xác minh trên3Car, Truck lo2 được chốt E4 chinh sau khi Minh xác nhận ego được phép gán nhãn; chưa có xác minh sau sửa/QC hoặc đáp án T7. Các kết quả ban đầu phía dưới là lịch sử, mục tái kiểm mới nhất được ưu tiên.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Theo báo cáo nhóm P1, frame s03f50: sửa pre-label tiết kiệm 60,0% công so vẽ mới; chưa coi đây là thao tác trực quan do tôi thực hiện. | ket-qua/prelabel_report.md: giữ 7, sửa 1, xóa 3, thêm 3; công 4,4 so vẽ mới 11. So Day24 v1: công từ 7,0 trước sửa xuống 4,6 sau sửa. | Khi trình bày, dẫn đúng nguồn nhóm/P1 và phân biệt công sửa với độ chính xác nhãn. |
| Lô của tôi ở vòng 1 | lo3: nghi L-YAW, chưa xác nhận; lo4: nghi L-SIZE trên Car. | Đã tái tính local: lo3 có 183 box, gồm 38 Cyclist; 7/17 Cyclist đủ điều kiện so hướng với Car gần trong 8 m lệch >135°, tương ứng 41,2%. lo4 có 170 box, gồm 135 Car; trung vị Car 3,5398 × 1,4863 × 1,2741 m; 0/135 Car nằm trọn Bảng 4.3; 48/135 = 35,6% bị E3 theo starter vì rule_size dùng cận bảng nới ±15%. Đây là số liệu script, chưa phải quan sát CVAT của tôi. | Đã đối chiếu batch_report của P1 tại 05a7f6e; nhận mô tả camera từ P3 cho lo3 và xác nhận co nhỏ Car của lo4. Không tự xoay Cyclist theo Car bên cạnh. |
| Lô của tôi ở vòng 2 | AI hỗ trợ P2 đã xác minh L-XY trên3Car ngoài vùng cảm biến; Pedestrian lo2 p10 được chốt OK theo mặt vỉa hè; Truck p26 là E4 chinh (xe con/SUV ego bị gán Truck), theo quy định ego Minh vừa xác nhận. | 12lượt P2 gồm7gốc+5phát sinh. Car lo1 s01f59:p10/s03f49:p39/s04f15:p22 cùng cần dịch thử(-0,4;+0,3)m; toàn212box ngoài3m tăng điểm56,1%. Cam08 xác nhận người đứng vỉa hè, base−mặt đỡ+0,2217m. | Duyệt ứng viên dịch riêngCar (script L-NONE), kiểm2box khác sau sửa và QC; không nhận bản dịch toànlô vì phát sinh cờL-Z. Đề nghị đổi class Truck→Car sau duyệt, không xóa ego; chưa thực hiện sửa. |
| Lô của tôi ở vòng 3 | Kế hoạch: kiểm bản lo6 sau sửa và kiểm chéo lo5; chưa xác minh thành công. | Đã tái tính lo6 gốc: 192 box; trung vị base−ground_z Car +0,51785 m (117 ca đo ground), Cyclist +0,55467 m (56 ca). lo5 có 182 box; hai ca dự kiến s01f40:p29 và s02f33:p11 có offset +0,447/+0,395 m, cần xem địa hình. | Dùng đúng lo6_fixed.json và ít nhất 2 box khác dùng sửa; chưa nhận bản sửa nên chưa ghi kết quả sau sửa. Với lo5, phân biệt đường dốc/vỉa hè và lệch thật trước khi ghi E2 hoặc kết luận cả lô. |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ độ cao lo2 s03f33:p10 không đủ để kết luận E2; sau tái kiểm chốt OK theo mặt đỡ thấy được. | Ground ring4m cho offset+0,4807m nhưng camera08 có người đứng vỉa hè; lớp nền đỡ gần chân median−1,4518m, base−1,2301m, chênh+0,2217m<0,3m. | Không dùng mặt đường thấp hơn thay mặt đứng của người; không suy một ca này bác bỏ mọi E2. Cảnh báo yaw lo3 vẫn chờ kiểm riêng. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Chưa có trường hợp thực tế được ghi nhận. | Chưa có mô tả trước/sau cho một box cụ thể. | Điền một box thực: lô, frame, pN và pp_id, vì sao định giữ, bằng chứng khiến đổi ý, mã E, mức độ và phép sửa. Không dùng box dự kiến thay cho ca đã xem. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: **Chưa có đáp án T7.** Tôi còn phân vân liệu dấu hiệu L-YAW của lo3 có phải xe đi ngược chiều hợp lệ. Sau khi nhận đáp án Coach, tôi sẽ ghi kết luận trước, đáp án, điều giữ/đổi và bằng chứng số. Chưa có quyết định cá nhân đã đổi để đưa vào slide 4.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?**

Lỗi một box là sai lệch riêng của một đối tượng (ví dụ E3: sai kích thước); lỗi cả lô là sai lệch có hệ thống lặp trên nhiều box trong một class hoặc toàn lô. Ví dụ nghi vấn L-SIZE trên Car của lo4: đã tái tính JSON gốc, 135 Car có trung vị dài × rộng × cao 3,5398 × 1,4863 × 1,2741 m, thấp hơn các cận dưới Car của Bảng 4.3 là 3,8 × 1,7 × 1,4 m; 0/135 nằm trọn cả ba khoảng. Cyclist có 29/30 trong bảng. Cần quan sát nhiều Car ở các frame và đối chiếu các lô khác trước khi xác nhận lỗi cả lô. Số liệu script chưa thay thế bằng chứng mở CVAT.

**2. Sau sửa, bằng chứng nào để giữ hay hoàn tác?**

Giữ phép sửa khi chỉ số mục tiêu cải thiện, không tạo sai lệch mới và ít nhất 2 box khác với các box dùng chẩn đoán xác nhận hình học phù hợp. Ví dụ lo1: báo cáo P1 ghi dịch thử dx=-0,4 m, dy=+0,3 m làm tổng số điểm trên mặt đất trong box tăng từ 30 678 lên 45 707, tức (45 707/30 678−1)×100 ≈ 49,0%. Đây là kết quả thử do nhóm bàn giao, chưa đủ để tôi xác nhận đã sửa thành công. Người vòng 3 của lo1 là P3, cần kiểm BEV trên các box khác như s04f15:p17 và s05f39:p18. Phần tôi xác minh lo6 phải bổ sung trung vị base−ground_z sau sửa so với trước +0,518 m (Car), +0,555 m (Cyclist), cùng side view của s01f56:p28 và s03f57:p30. Nếu độ lệch tăng hoặc box xuyên đất/bao vật kém hơn thì hoàn tác, ghi tham số và chỉ số vào fix_log.csv rồi tái kiểm.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?**

Chọn **Hold** vì 7 < 8 box tối thiểu mỗi lô. QC toàn bộ 7 box trong bán kính ngang 50 m, bù mẫu từ các lô khác để đủ 60 nếu còn dữ liệu; nếu tổng số đủ điều kiện của cả 6 lô dưới 60 thì xem hết và ghi số thực tế vào decision.md. Ghi Hold và `qc_shortfall: "Còn 7 box trong bán kính 50 m sau sửa"` trong mục lô tương ứng ở ket-qua/diagnosis.json; thêm nguyên nhân gốc phù hợp bằng chứng, chẳng hạn quy trình nếu thiếu mẫu do quy trình. Ghi seed 3TKCHANTO và lý do trong decision.md. Giữ Hold đến lúc nộp. Nếu có sửa, final_file trỏ đúng loN_fixed.json. Không sửa diagnosis.json đã khóa sau T7.

## Dữ liệu cần bổ sung trước khi nộp

Báo cáo sau sửa; các dòng audit P2 thực tế; QC lo3 và lo4 trên đúng phiên bản cuối; 1–2 mô tả camera/3D lo1 cho TK-1; một box đã đổi ý; đáp án T7 và câu tự đối chiếu. Chỉ đổi nhãn trạng thái thành hoàn chỉnh sau khi bổ sung các bằng chứng này.

## Điểm yếu Day24 đóng góp cho T5

Đã đọc `C:/VinUni/lab24/K5-L23-Day24-NhungAnhChang3Chan-Cuboid-Chain-Student/ket-qua/audit_log_r2.csv`: 17 dòng có mã gồm 14 E8, 1 E4, 1 E6, 1 E5; cột `co_bi_script_co` đều là `khong`. Riêng E8 là 0/14 ca được script bắt theo audit. Một ví dụ ghi Minh kiểm là Day24 L2 s01f44, box 7379 Car: vật xa bị xe gần che, đổi occluded 0→1, mức nhe. Không suy những số này thành tỷ lệ lỗi toàn bộ nhãn hoặc độ chính xác Gold; không trộn ID Day24 với pp_id Day25.

Bài học áp dụng Day25: dùng camera để xác nhận che khuất và hướng thật, giữ cảnh báo script ở mức giả thuyết cho đến khi có quan sát. Danh sách và bằng chứng số để P1 tổng hợp ở [docs/P2-handoff.md](../../docs/P2-handoff.md).


## Cập nhật bàn giao bằng Browser Use

Đã kiểm metadata hai task trên giao diện browser tích hợp, lưu hướng dẫn kiểm trực tiếp trong Task description/Annotation guide của lo3 và lo4; không điều khiển desktop. Nhãn gốc và trạng thái job chưa được đánh dấu hoàn tất. Hồ sơ nhóm TEAM đã điền; số liệu và danh sách ca chia sẻ ở [P2-numeric-review](../../docs/P2-numeric-review.md), đóng góp TK-1 ở [bản nháp](../../docs/P2-TK1-draft.md). Chưa coi các thao tác chuẩn bị này là lượt mở box hoặc QC đã đạt.

## Bàn giao mới của P1

Đã đồng bộ đến 05a7f6e và đổi tên báo cáo theo 03129; MSSV đầy đủ vẫn giữ trong thông tin cá nhân. P1 đã khôi phục labkit/git_gate.py và tests/test_final_submission.py nguyên bản đề theo quy ước Coach dùng 5 số cuối. Vòng 2 chỉ xem/ghi bằng chứng: pass=2, reviewer=P2, opened=Y, fixed=N. Không ghi người khác đã kiểm nếu chưa có xác nhận thật.

## Kiểm tra độc lập khi không ngồi máy P1

Chi tiết tại [P2-independent-check](../../docs/P2-independent-check.md): bản sao lo1 task48/job47 và lo2 task49/job48; 57 test đạt; batch_report và 516 flags của P1 khớp chạy lại. Log 7 lượt AI hỗ trợ P2 đã ghi nguồn bản sao và trạng thái chờ Minh duyệt. Hai dòng còn PENDING, chưa có QC hoặc kết luận sau sửa. Không thay lịch sử ai thực hiện hoặc coi các ca chưa chắc là OK.

## Lượt tái kiểm mới nhất

Xem [P2-recheck-results](../../docs/P2-recheck-results.md). Số lượt P2 hiện12; còn1ca Truck chờ quy định ego. Đã có bằng chứng L-XY ở3Car; hai bản dịch thử chỉ nằm local, chưa nghiệm thu sau sửa/QC. Phần trước mô tả lịch sử ban đầu, kết quả trong mục này là cập nhật mới nhất.

**Cập nhật cuối lượt:** hai ca PENDING đã phân loại (Pedestrian OK; ego Truck E4 chinh). 12dòng audit có code/level hợp lệ. Phân loại này do AI hỗ trợ P2, chưa thay cho xác nhận trực tiếp của Minh hoặc nghiệm thu QC cả lô.
