# Bàn giao P2 hiện hành

Cập nhật 11/12/2026: đã áp các gói Minh duyệt F1–F4. Nhãn hiện hành ở ket-qua/lo1_fixed.json(v2),lo2_fixed.json,lo5_fixed.json;đã đồng bộ bản sao CVAT48/49/50. Chi tiết tham số,hash,bằng chứng và đổi pN: [P2-applied-fixes.md](P2-applied-fixes.md).

- lo1:142Car dịch(-0,4;+0,3)m,78box lớp khác giữ nguyên. Hai ca khác sau sửa tăng footprint533→951 và76→506. Ca s05f39:p32 đã được duyệt hạ thêm0,7725m;đáy gần trùng nềnước lượng,E2 đã hết. Chỉ z của box này đổi;class vẫn Car và chưa xác nhận độc lập do che khuất.
- lo2:ego s05f28:p26 Truck→Car,hình học không đổi;Pedestrian s03f33:p10 OK theo mặt vỉa hè.
- lo5:xóa nhãn cây pp_id634 tại nguồn s01f40:p29;182→181box. pp_id186 s02f33:p11 occluded=True. E3 phụ W1,6548m chưa sửa. Các pN sau xóa đã có bảng đổi.
- Cờ script516→510→509,lo1/lo2/lo5 L-NONE. lo3/lo4/lo6 vẫn dùng nguồn gốc,cần chạy lại khi có bản sửa cuối.
- Audit P2 có17sự kiện,9dòng fixedY cho7box nguồn khác nhau;fix_log6dòng thao tác. Không có QC hoặc kết luận Release. Phân bổ dự kiến chạm40nếu không có lượt trùng/dự phòng khác;cần gộp P1/P3 trước mở thêmT4.
- TEAM/báo cáo dùng03129;phiếu sáu dòng+3exit ticket vàTK-1 đã cập nhật;bộchấm nguyên bản.

## Cần bàn giao để hoàn tất P2

| Cần nhận | Việc P2 còn làm |
| --- | --- |
| lo6_fixed.json,fix_log phần nhóm và IDbox chẩn đoán | Kiểm ít nhất2box khác sau sửa lo6;so median base−ground Car+0,51785/Cyclist+0,55467m bản gốc. Kiểm lại ngân sách trước mởT4. |
| Kết luận lo3/lo4,lo4_fixed nếu sửa;final_file vàqc.csv từ nhãn cuối | QC lo3/lo4 reviewerP2,đúng lot_sha256;không dùng mẫu/hash cũ. |
| Audit P1/P3/các lượt dự phòng | Tính tổng thật≤40,tính cả lượt mở trùng;không xóa lịch sử để ép số. |
| Đáp ánCoachT7 | Câu tự đối chiếu vàslide4;không sửa diagnosis đã khóa. |

## Tin nhắn copy gửi nhóm

Minh(P2–03129) đã cập nhật nhãn sau sửa vàlog:
- lo1 dịch142Car(-0,4;+0,3)m;riêng s05f39:p32 pp_id931 hạ thêm0,7725m theo duyệt,đáy về nềnước lượng vàhếtcờE2. lo2 egoTruck→Car. lo5 bỏ box câypp_id634+bậtoccludedpp_id186. Đồng bộ bản saoCVAT48/49/50 và đọc lại khớp file.
- Script6lô còn509flags so516gốc;lo1/lo2/lo5 L-NONE. Class của p32 chưa xác nhận độc lập do camera bịxe buýtche;lo5 cònE3phụ chiều rộng. ChưaQC/Release.
- AuditP2=17sựkiện,fix_log6dòng. Kếhoạch dự kiến chạm40nếu không cólượttrùng/dựphòng khác,cần gộp auditP1/P3 trước mở thêmT4. Chúý lo1đãđổihash sauhạz vàlo5đổipN sauxóa.
- Cần lo6_fixed+fix_log+IDbox chẩnđoán,nhãncuối lo3/lo4+qc.csv đúnghash,đápánT7 đểchốtP2. Chi tiết tại docs/P2-applied-fixes.md.
