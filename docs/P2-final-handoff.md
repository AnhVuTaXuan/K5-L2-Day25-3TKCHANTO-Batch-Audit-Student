# Bàn giao P2 hiện hành

Ngày 11/12/2026. Đã áp dụng gói Minh duyệt vào ket-qua/lo1_fixed.json,lo2_fixed.json,lo5_fixed.json và đồng bộ bản sao CVAT task48/49/50. Chi tiết phạm vi, bằng chứng và hash: [P2-applied-fixes.md](P2-applied-fixes.md). Các ghi chép trước lần duyệt là lịch sử.

- lo1: dịch riêng142Car(-0,4;+0,3)m,78box lớp khác không đổi. Hai box khác sau sửa tăng điểm footprint533→951 và76→506. Ca s05f39:p32 còn E2chinh từ bản gốc (+0,7725m), chưa sửa z/class vì đối tượng bị xe buýt che trên camera.
- lo2: s05f28:p26 Truck→Car, giữ hình học và nhãn ego theo policy Minh đã xác nhận. Pedestrian s03f33:p10 vẫn OK theo mặt vỉa hè.
- lo5: bỏ box cây nguồn s01f40:p29 pp_id634,182→181box; s02f33:p11 pp_id186 đặt occluded=True. E3 phụ về W1,6548m chưa sửa. pN sau box bị xóa đã có bảng đổi.
- Báo cáo sau sửa đủ6lô:510flags so516gốc;lo1/lo2/lo5 L-NONE. lo3/lo4/lo6 vẫn dùng nguồn gốc và còn cảnh báo, cần chạy lại khi có bản sửa cuối.
- Audit P2 có16sự kiện,7dòng fixed=Y cho lỗi chính đã xử lý; fix_log5dòng thao tác. Hai tham số dx/dy áp cùng142box. Chưa có QC hoặc quyết định Release.
- Script P1 tái lập khớp trước sửa; TEAM dùng03129; bộ chấm giữ nguyên. Phiếu cá nhân sáu dòng+3exit ticket đã cập nhật; TK-1 có bằng chứng sau sửa.

## Cần bàn giao để hoàn tất P2

| Cần nhận | Việc P2 còn làm |
| --- | --- |
| lo6_fixed.json,fix_log phần nhóm và IDbox chẩn đoán | Kiểm ít nhất2box khác sau sửa lo6; so với median base−ground Car+0,51785m/Cyclist+0,55467m bản gốc. |
| Kết luận lo3/lo4,lo4_fixed nếu sửa; final_file và qc.csv từ nhãn cuối | Chấm QC lo3/lo4 reviewer=P2,giữ đúng lot_sha256; không dùng mẫu/hash cũ. |
| Audit P1/P3 và các lượt dự phòng đã dùng | Tính tổng thật≤40. Hai lượt lo1 sau sửa P2 thay phân công P3 nếu P3 chưa thực hiện; nếu đã thực hiện phải tính tất cả. |
| Đáp án Coach T7 | Viết câu tự đối chiếu và slide4; không sửa diagnosis đã khóa. |

## Tin nhắn copy gửi nhóm

Minh (P2–03129) đã push gói sửa được duyệt và hồ sơ bàn giao:
- lo1 dịch riêng142Car(-0,4;+0,3)m;lo2 ego s05f28:p26 Truck→Car;lo5 xóa box cây pp_id634 và bật occluded cho pp_id186. Nhãn cuối ở ket-qua;đã đồng bộ và đọc lại toàn bộ bản sao CVAT48/49/50 khớp.
- Chạy lại6lô có510flags so516gốc;lo1/lo2/lo5 L-NONE. Hai box lo1 khác sau sửa cải thiện footprint533→951 và76→506. Ca s05f39:p32 còn E2chinh từ bản gốc,không tự sửa thêmz/class;lo5 còn E3 phụ về chiều rộng.
- Audit P2 hiện16sự kiện,fix_log5dòng. Các lượt kiểm camera/điểm local được ghi rõ,không tính là mở UI CVAT. Chưa QC hoặc Release. Gộp audit P1/P3 để kiểm tổng40;tránh mở trùng2ca lo1 sau sửa.
- Cần lo6_fixed+fix_log+IDbox đã chẩn đoán;nhãn cuối lo3/lo4+qc.csv đúng hash;đáp ánT7 để hoàn tất P2. Chi tiết/hash/bảng đổi pN tại docs/P2-applied-fixes.md.
