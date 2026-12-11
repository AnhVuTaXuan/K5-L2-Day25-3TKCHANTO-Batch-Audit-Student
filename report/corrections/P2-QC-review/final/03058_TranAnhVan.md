# Phụ lục đính chính cá nhân — Trần Anh Văn (P3)

Mã nộp 03058, nhóm 3TKCHANTO. Tổng hợp từ hồ sơ hiện có, không phải lời xác nhận mới của thành viên về thao tác trực tiếp. Báo cáo gốc ở report/team/ và các tag được giữ nguyên. Bản tổng hợp đối chiếu nhánh đính chính tại 852f5b5.

## Phần việc theo nguồn

Nguồn có 19 sự kiện:7 UI và 12local; QC lịch sử 19 box. Hai UI sau sửa lo6 thuộc−0,54m. Bằng chứng lo4 nguồn là trước scale; không ghi đã nghiệm thu bản cuối.

Trạng thái chung: lo3/lo4/lo6=182/165/189 box; 9 phép xóa bổ sung được Minh duyệt; QC 60/60 dòng đúng mẫu/hash nhưng còn lỗi. Các nhận xét của vai khác được dẫn nguồn, không nhận thành quan sát trực tiếp của P3.

## Ba câu exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?** L-Z lo6: median đáy-ground Car +0,51785m/Cyclist +0,55467m, khác lo5+0,14330/+0,02646m. Cùng kiểu lệch theo nhiều vật hỗ trợ lỗi cả lô; Cyclist trên cây chỉ là E6 lẻ.

**2. Sau sửa, bằng chứng nào để giữ hoặc hoàn tác?** Trên bản −0,54m: pp918 gap+0,60937→+0,06937m, pp500+0,56733→+0,02733m, có ghi nhận UI task2830649/job4818338. Đây là bằng chứng phiên bản đó; không chứng nhận−0,50m hoặc nhãn sau xóa. Hai box khác mẫu chẩn đoán phải gắn đúng phiên bản và phương pháp; QC T6 không tự tạo sự kiện T4.

**3. Nếu chỉ còn 7 box đủ QC?** Chọn Hold, ghi qc_shortfall và root_cause có căn cứ, final_file trỏ đúng nhãn; xem đủ 7 trong phạm vi 50 m và bù lô khác nếu còn dữ liệu để đạt 60 tổng. Không nhận 7/7 là đủ 8/lô. Nếu cả bộ thiếu 60 thì ghi số thực tế; không đổi diagnosis đã khóa để hợp thức hóa.

## Tự phản biện T7 và trạng thái hiện hành

Coach không công bố đáp án theo Minh. Không còn ghi “chờ đáp án”, không nhận đã so Gold hoặc có phản biện chưa xảy ra. Tự phản biện: đủ mẫu/cờ script không thay vật thật, nguồn phiên và giới hạn bằng chứng. Không giữ tuyên bố đã thống nhất 6 Release chỉ vì bộ chấm cấu trúc hợp lệ.

Đề xuất nội dung đang là Release lo1/lo2/lo5; Hold lo3/lo4/lo6, có giải thích và root_cause trong lot-assessment.csv. Đây không phải xác nhận P3 hoặc Coach đã đồng ý. Còn nguồn 8 audit P2, nghiệm thu T4 lo4/lo6 đúng bản và cách tiếp nhận đính chính. Lần hoàn thiện báo cáo thêm 0 lượt T4, không xem ảnh hoặc thay nhãn.

Nguồn: FINAL-REPORT.md, audit-event-ledger.csv, acceptance-evidence.csv; report/team/03058_TranAnhVan.md ở fe079d5; docs/P2-QC-after-P3.md và docs/P3-handoff.md ở bd2cdb1/d84b816.
