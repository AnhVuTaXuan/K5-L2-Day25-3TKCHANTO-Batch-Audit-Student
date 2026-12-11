# Bàn giao P2 hiện hành

Cập nhật ngày11/12/2026. Đã áp dụng các gói Minh duyệt F1–F4 vào ket-qua/lo1_fixed.json, lo2_fixed.json, lo5_fixed.json và đồng bộ bản sao CVAT48/49/50. Chi tiết tham số, hash và đổi pN ở [P2-applied-fixes.md](P2-applied-fixes.md). Các ảnh/điểm chỉ lưu local.

## Đã hoàn thành với dữ liệu hiện có

- Giữ task gốc lo3/lo4, đọc báo cáo vòng1, tái lập kết quả P1 đủ6 lô. Kiểm API mới nhất:task46 có183 box, task47 có170 box; geometry, class, occluded, pp_id vẫn khớp nguồn. Đây là kiểm số liệu, không ghi thêm lượt mở box hoặc kết luận chưa ai từng xem.
- lo1:142 Car dịch(-0,4; +0,3)m;78 box lớp khác giữ nguyên. Hai box khác sau sửa tăng footprint533→951 và76→506. Riêng s05f39:p32 pp_id931 hạ thêm0,7725m; đáy gần trùng nền ước lượng, E2 đã hết. Class vẫn Car, chưa xác nhận độc lập do che khuất.
- lo2:ego s05f28:p26 Truck→Car, hình học giữ nguyên; Pedestrian s03f33:p10 OK theo mặt vỉa hè.
- lo5:xóa box cây nguồn s01f40:p29 pp_id634,182→181 box; bật occluded cho s02f33:p11 pp_id186. E3 phụ W1,6548m chưa sửa; pN sau xóa đã có bảng đổi.
- Script509 flags so516gốc; lo1/lo2/lo5 L-NONE. lo3 L-YAW, lo4 L-SIZE, lo6 L-Z+L-YAW vẫn dùng nhãn nguồn do chưa có bản cuối khác.
- T5 có TK-1, TK-3, TK-4 cho ba vấn đề khác nhau. TK-2 giữ cho lo4 của P3 theo phân công trước. Đã có bảng12 box từng có lỗi chính theo class×cự ly×lô, và so sánh Day24 tại [P2-T5-contribution.md](P2-T5-contribution.md), để P1 ghép model_defect_report.md.
- Phiếu cá nhân03129_DinhHuuMinh.md đủ sáu dòng và ba exit ticket theo dữ liệu hiện có; T7 để chờ đáp án thật. Checkpoint audit đạt cấu trúc. Không sửa bộ chấm, không tạo tag khóa/nộp.

## Ngân sách và giới hạn

Audit P2 có17 sự kiện,14 box nguồn khác nhau;9 dòng fixedY cho7 box lỗi nguồn khác nhau. fix_log6 dòng; hai dòng dx/dy áp cùng142 Car, không cộng thành284 box. Lượt mở lại vẫn được tính. Lần hoàn thiện T5/bàn giao này không mở thêm box hoặc sửa nhãn.

Nếu P3 chưa kiểm trùng phần lo1 mà P2 thay và không có dự phòng khác, phân bổ34+6phát sinh=40. Chưa có audit P1/P3 để xác nhận tổng thật; phải gộp trước khi mở thêmT4. Các ca xem camera/điểm local và kiểm API đã được mô tả đúng phương pháp; chưa có QC hoặc quyết định Release.

## Phần cần nhận để tiếp tục

| Cần nhận | P2 sẽ làm |
| --- | --- |
| Bản cuối lo6, nếu sửa thì lo6_fixed.json; fix_log và IDbox đã dùng chẩn đoán | Xác minh ít nhất2 box khác sau sửa, khi ngân sách đã được đối chiếu. So với median base−ground Car+0,51785m/Cyclist+0,55467m bản gốc. |
| Kết luận cuối lo3/lo4, lo4_fixed.json nếu sửa; final_file vàqc.csv được rút từ đủ6 nhãn cuối | QC lo3/lo4 reviewerP2, đúng lot_sha256; không lấy nhãn gốc thay bản cuối chưa bàn giao. |
| Audit P1/P3 và lượt dự phòng đã dùng | Gộp tổng thật, tính cả lượt trùng, không xóa lịch sử để ép≤40. |
| Đáp ánCoachT7 | Câu tự đối chiếu vàslide4; không sửa diagnosis đã khóa. |

Sau khi chốt đủ nhãn cuối, P1 rút mẫu đúngseed3TKCHANTO bằng scripts/qc_sample.py draw data --group 3TKCHANTO --fixed ket-qua --out ket-qua/qc.csv. P2 điền các dòng lo3/lo4, giữ lot_sha256 và dùng scripts/check_qc_p2.py để soát hình thức; rồi nhóm tổng hợp QC với --data data --fixed ket-qua. Chưa chạy rút mẫu trong lần này vì chưa chốt lo3/lo4/lo6.

## Tin nhắn copy gửi nhóm

Minh (P2–03129) bàn giao bản mới nhất, anh em git pull trước khi gộp:

1. Nhãn đã duyệt ở ket-qua:lo1 dịch riêng142 Car(-0,4; +0,3)m; riêng s05f39:p32 pp_id931 hạ thêm0,7725m, hết E2. lo2 ego s05f28:p26 Truck→Car. lo5 bỏ box cây pp_id634 và bật occluded cho pp_id186. Đã đồng bộ và đọc lại bản sao CVAT48/49/50 khớp file.
2. Script đủ6 lô còn509 flags so516gốc; lo1/lo2/lo5 L-NONE. Class của lo1 p32 vẫn cần xác nhận độc lập; lo5 còn E3phụ chiều rộng. ChưaQC/Release. Hashlo1 đã đổi sau hạz, pN lo5 đã đổi sau xóa—dùng nhãn cuối để rút QC.
3. Audit P2=17 sự kiện, fix_log6 dòng; chưa có logP1/P3 nên chưa chốt tổng≤40. Lần này không mở thêm box. P3 tránh kiểm trùng hai ca lo1 mà P2 đã kiểm sau sửa.
4. T5 đã có TK-1, TK-3, TK-4; giữ TK-2 cho lo4 của Văn. Bảng class×cự ly×lô và so sánh Day24 ở docs/P2-T5-contribution.md để Vũ ghép model_defect_report.md. Phiếu03129_DinhHuuMinh.md và3 exit ticket đã cập nhật; checkpoint audit đạt cấu trúc.
5. Để hoàn tất P2, cần bản cuối lo6+fix_log+IDbox chẩn đoán; nhãn cuối lo3/lo4+qc.csv đúnghash; audit P1/P3; đáp ánT7. Hai task gốc lo3/lo4 trên máy Minh vẫn khớp nguồn, không có sửa mới để xuất. Bàn giao và hướng dẫn tiếp nhận ở docs/P2-final-handoff.md.
