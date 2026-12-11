# TK-1 · Lệch footprint Car lo1

- **Mã:** TK-1.
- **Batch:** lo1; phạm vi trực quan xác nhận: Car.
- **Mức:** chinh.
- **Trạng thái:** mở; gói dịch Car đã áp và kiểm lại, còn QC và phản hồi Coach.
- **Kiểu:** L-XY, biểu hiện E7 trên các box mẫu.
- **Hiện tượng:** 3/3 Car ngoài vùng cảm biến ở3frame có biên footprint hụt cụm điểm cùng hướng. Dịch thử dx=-0,4m, dy=+0,3m (norm0,5m) làm box ôm các bề mặt quan sát tốt hơn. Không coi mọi220box đã được xác nhận sai.
- **Bằng chứng:** batch_report.json và script P1 tái lập khớp; docs/P2-recheck-results.md; audit_log.csv các dòng P2 pass2 E7 pp_id603/201/72. P2 xem camera03 vật thật và biểu đồ BEV local nền sáng. Không đính kèm ảnh/point cloud.
- **Ví dụ:** s01f59:p10 pp_id603 (340→846 điểm footprint tại dịch thử); s03f49:p39 pp_id201 (146→691); s04f15:p22 pp_id72 (201→935).
- **Đối chứng:** bỏ7box trong3m quanh cảm biến vẫn có212box tăng25442→39715điểm (+56,1%) tại cùng dịch thử; không phải chỉ vài box gần cảm biến kéo lệch phép đo.
- **Tác động:** lo1 có220box gốc, 142Car. BaCar mở trực tiếp không ôm đủ các bề mặt; có nguy cơ sai hình học và gây thêm công sửa/QC. Chưa quy nguyên nhân gốc cho model hay cảm biến khi chưa đối chiếu chuỗi tọa độ/calibration đầy đủ.
- **Đề nghị:** kiểm pipeline tọa độ/hậu xử lý; ưu tiên thử trong phạm vi Car đã có bằng chứng, đối chiếu lô khác; xác minh ít nhất2box khác sau sửa và rút QC từ nhãn cuối.
- **Đã làm:** Minh đã duyệt và áp dịch riêng142Car trong ket-qua/lo1_fixed.json,đồng bộ bản sao task48. Đọc lại toàn bộ220box khớp nhãn cuối. Script lo1 L-NONE;78box lớp khác và toàn bộ z/yaw/LWH/pp_id giữ nguyên. Hai ca khác sau sửa s01f29:p2 và s05f39:p32 tăng footprint533→951,76→506. Ca p32 còn E2chinh từ bản gốc (+0,7725m sau,+0,7704m trước),chưa sửa thêmz/class và chưa nghiệm thu cảbox. Chi tiết docs/P2-applied-fixes.md;chưa QC/Release.
