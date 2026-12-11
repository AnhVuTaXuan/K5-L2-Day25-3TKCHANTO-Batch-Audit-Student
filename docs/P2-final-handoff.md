# Bàn giao P2 hiện hành

Ngày11/12/2026. Tài liệu này thay các trạng thái PENDING/tổng12lượt trong ghi chép lịch sử. Người thao tác là AI hỗ trợ P2; Minh chưa trực tiếp xác nhận nhận xét. Không gán lời xác nhận cho P1/P3.

## Phần đã hoàn thành có bằng chứng

1. Giữ task gốc lo3/lo4 (46/45;47/46) và đọc báo cáo vòng1. Script P1 cùng516flags tái lập khớp đủ6lô;57test đạt ở lần kiểm trước. TEAM/báo cáo dùng03129; giữ nguyên bộ chấm.
2. Vòng2:12sự kiện lo1/lo2 gồm các lần mở lại. Pedestrian lo2p10 OK theo mặt vỉa hè; ego Truckp26 E4chinh sau khi Minh xác nhận cho phép gán ego. lo1 xác nhận E7 trên3Car/3frame với cùng dịch thử(-0,4;+0,3)m. Không còn mã PENDING.
3. Vòng3 lo5:hai ca kiểm chéo nguồn bằng camera local+điểm thô, chưa mở UI do Browser mất kết nối. p29s01f40 E6chinh (cây gán người), p11s02f33 E8nhe (hàng rào che MPV). Log bảo thủ tính thêm2lượt. Không từ hai ca này kết luận lỗi cả lô.
4. TK-1 có mô tả3Car và số liệu trước/giả định sau; Day24 có14/17dòng E8 mà script không bắt trong mẫu audit. Phiếu cá nhân sáu dòng và3exit ticket đã viết theo bằng chứng hiện có, phần T7 để chờ đáp án thật.
5. Gói ứng viên F1/F2/F3 có tham số, phạm vi, hash tại P2-proposed-fixes.md; chỉ lưu nhãn thử local. Chưa đổi fixed=N hoặc quyết định Release.

## Việc còn phụ thuộc bàn giao

| Cần nhận | Dùng để hoàn tất | Trạng thái hiện tại |
| --- | --- | --- |
| lo6_fixed.json,fix_log.csv,ID2box đã dùng chẩn đoán | P2 kiểm ít nhất2box khác sau sửa; so median Car/Cyclist với+0,51785/+0,55467m bản gốc | Chưa có file cuối trong repo |
| Kết luận lo3 và lo4,lo4_fixed nếu sửa; diagnosis/final_file và qc.csv được rút từ bản cuối | Chấm QC lo3/lo4 reviewer=P2,giữ lot_sha256,mẫu seed3TKCHANTO; chạy check_qc_p2.py và tổng hợp QC nhóm | Chưa có mẫu hoặc nhãn cuối; không chấm nhãn gốc rồi gọi là QC sau sửa |
| Audit P1/P3 và nhật ký dự phòng | Kiểm ngân sách toàn nhóm≤40 trước mở thêm | Log đang có14sự kiện của P2, không phải tổng nhóm. Cơ sở34+5phát sinh=39 nếu người khác chưa dùng dự phòng. Hai lượt lo5 nằm trong phân bổ vòng3 gốc. |
| Đáp án Coach T7 | Câu tự đối chiếu,quyết định thật/slide4; không sửa diagnosis đã khóa | Chưa được cung cấp |

Không cần đợi các file này để đọc bằng chứng hoặc duyệt gói đề xuất. Cần đúng dữ liệu cuối trước khi xác minh sau sửa/QC. Nếu nhóm tách ra và Minh tự làm vai khác, phải ghi lại phân công thực tế; không ghi Văn/Vũ đã kiểm thay mình.

## Tin nhắn copy gửi nhóm

Minh (P2–03129) bàn giao bản cập nhật có AI hỗ trợ:
- Đã tái lập script P1:batch_report và516flags khớp; bộ kiểm đề giữ nguyên. Phiếu cá nhân đúng tên report/team/03129_DinhHuuMinh.md.
- Log P2 hiện14sự kiện (12lo1/lo2,2lo5; gồm lượt mở lại). Hai ca PENDING lo2 đã chốt:Pedestrian s03f33:p10 OK theo vỉa hè;ego s05f28:p26 E4chinh,đề nghị Truck→Car,không xóa ego. lo1 có3Car/3frame cùng L-XY,dịch thử(-0,4;+0,3)m;TK-1 đã có bằng chứng.
- lo5:s01f40:p29 pp_id634 E6chinh (cây gán Pedestrian);s02f33:p11 pp_id186 E8nhe (xe bị hàng rào che nhưng occluded=False). Hai ca xem ảnh/điểm local vì Browser mất kết nối,đã ghi phương pháp và tính bảo thủ vào ngân sách;chưa xác nhận trên UI CVAT.
- Gói đề xuất:lo1 chỉ dịch142Car;lo2 đổi riêng class ego;lo5 bỏ box cây+đặt occluded. Chi tiết/hash ở docs/P2-proposed-fixes.md;chưa áp nhãn cuối,chưa Release.
- Để P2 hoàn tất,cần lo6_fixed+fix_log+IDbox đã chẩn đoán;nhãn cuối lo3/lo4(lo4_fixed nếu sửa)+qc.csv đúng hash;đáp ánT7. Gộp audit P1/P3 để xác nhận tổng≤40 trước mở thêm. Bàn giao hiện hành ở docs/P2-final-handoff.md.
