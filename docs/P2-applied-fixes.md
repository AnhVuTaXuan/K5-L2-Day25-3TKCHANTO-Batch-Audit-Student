# Kết quả áp dụng gói sửa đã duyệt

Cập nhật 11/12/2026 sau khi Minh duyệt hạ riêng lo1/s05f39:p32. Nhãn cuối: ket-qua/lo1_fixed.json phiên bản2;lo2_fixed.json vàlo5_fixed.json giữ nguyên. Đồng bộ bản sao CVAT máy Minh owner ongbin123:48/job47,49/job48,50/job49. Các lần đọc lại kiểm đủ546cuboid còn lại; sau sửa mới nhất chỉ z của SID8016 thay đổi,219box khác của lo1 giữ nguyên. Không sửa task gốc trên máy Vũ/Văn; chưa đánh dấu job hoàn tất.

| Gói | Đã áp | Kiểm phạm vi |
| --- | --- | --- |
| F1 lo1 | 142Car dịch(-0,4;+0,3)m | Tổng220box;78box lớp khác giữ nguyên. F1 giữ z/yaw/LWH/pp_id; F4 bên dưới đổi riêng z của1Car sau đó. |
| F2 lo2 | s05f28:p26 Truck→Car | Tổng145box; chỉ đổi class1box và ánh xạ thuộc tính label Car qua API; hình học không đổi. |
| F3 lo5 | Bỏ pp_id634 nguồn s01f40:p29; đặt occluded=True cho pp_id186 s02f33:p11 | 182→181box; chỉ bỏ1box/đổi1cờ. E3 phụ về W1,6548m chưa sửa. |
| F4 lo1 | s05f39:p32,pp_id931,SID8016 hạ dz=-0,7725m | z từ−0,1005→−0,8730m; chỉ1trường của1box đổi. XY/LWH/yaw/class giữ nguyên. |

## Kiểm sau hạ p32

Đáy từ−1,0333→−1,8058m,so với nền đường ước lượng−1,805813m: khoảng hở+0,772513m→gần0m theo độ làm tròn. Sai số khoảng0,000013m chỉ là sai số số học so với ước lượng nền,không phải độ chính xác đo thực tế. rule_base không còn E2 ở box này. Số điểm trong cuboid380→395; không dùng chỉ số này để khẳng định class/vật thể đã đúng.

Đã xem biểu đồ side trước/sau từ cùng điểm thô local; ảnh chỉ lưu local/minh/lower_p32_20261211/p32_lower_before_after.png. Không mở UI CVAT trong lần này; đồng bộ và kiểm trạng thái annotation qua API. Camera vẫn chiếu về vùng xe buýt/che khuất; danh tính đối tượng/classCar còn cần xác minh,không tự đổi class hoặc tăng chiều cao để ôm tất cả điểm lân cận. Chưa QC hoặc Release.

Chạy lại script đủ6lô với --fixed ket-qua: tổng cờ516gốc→510sauF1–F3→509sauF4. So từng cờ trước/sau F4: chỉ mất đúng E2 lo1/s05f39:p32,không thêm cờ mới. lo1/lo2/lo5 vẫn L-NONE;lo3 L-YAW,lo4 L-SIZE,lo6 L-Z+L-YAW (chưa có bản sửa mới của3lô này). Giữ batch_report.json và flags.csv gốc;batch_report_sau_sua.json phản ánh các file hiện có,phải chạy lại khi nhận nhãn cuối lo4/lo6.

## Kiểm F1 trước lần hạ F4

Hai box khác ba box dùng chẩn đoán E7: s01f29:p2 pp_id122 tăng footprint533→951,điểm3D547→965,base−nền+0,0436m và được ghi OK theo tiêu chí đã kiểm. s05f39:p32 pp_id931 tăng footprint76→506,điểm3D45→380 nhưng còn E2;Minh sau đó duyệtF4 ở trên. Phép F4 giữ XY nên không thay footprint; nó thay dải cao của phép đếm3D. Không trộn các định nghĩa điểm.

## Log và ngân sách

Audit có17sự kiện P2:lo1=10,lo2=5,lo5=2;9dòng fixed=Y cho7box nguồn khác nhau,không dùng số sự kiện làm số lỗi độc lập. Truck lo2 và E2p32 mỗi ca có2sự kiện đã sửa. Dòng tái kiểm F4 giữ codeE2/fixedY để ghi lỗi đã được sửa;note nói rõ E2 không còn hoạt động. Các E3 chưa sửa vẫn fixedN. fix_log6dòng;dx/dy áp cùng142Car,không cộng thành284box. recheckedY ghi nhận kiểm phạm vi/API/tiêu chí đã nêu,không thay QC.

Bảo thủ tính thêm1lượt mở lại p32 choF4. Nếu P3 chưa kiểm trùng phần lo1 mà P2 thay và dự phòng chưa dùng nơi khác,phân bổ34+6phát sinh=40;đã dùng hết dự phòng theo kế hoạch đó. Chưa có audit P1/P3 nên chưa xác nhận tổng nhóm thực tế. Không xóa lượt cũ hoặc mở thêm boxT4 trước khi gộp log.

## Hash nhãn hiện hành

Hash bản WindowsCRLF khớp file local;Git chuẩn hóaLF;lot_sha256 QC dùng framesJSON chuẩn hóa và không đổi theo xuống dòng. Hash lo1 thay sauF4,phải rút mẫuQC từphiên bản mới,không dùng hash lo1 trướcF4.

| Lô | SHA256 tệp local | SHA256 tệp LF trên Git | lot_sha256 cho QC |
| --- | --- | --- | --- |
| lo1 | 6e2575d8f2b0c7d7b3ad1d188ef2effd9fd0a1e70f52ac469604958675bff8e9 | 85619fa6afa1bb461ccbe9abca8c7bdfdb138cdbb5db5c7b811a13a73f903a6c | 58216cc56274493cd3089808d1e0662691567a46bba3666d921136673009bf54 |
| lo2 | 8b6b48783d37e5a7e374343145c64833f131e68cf69b05e68361b559f60b235c | 73de38e7585a9eb141e54c7c8096583297700ab5fd426809dce51d990e7b15a6 | 61c07a1fbbaf80517433ff18aef8ec8522a9210a1491c9bdf4447b1120a3daa4 |
| lo5 | 52e61f5e37c9e63c3b553827d107a97de9d80d7fb6a03196e4e435a09233831d | 26264c0305602f780b133a99e36df5c8920a86468e17853405879659518f60fa | 66c8282d87b0470989bafa6e7db578ba6c0fea0c3451578659dbe263c41fa576 |

## Đổi pN sau xóa trong s01f40 của lo5

p1–p28 giữ nguyên. Các frame khác giữ nguyên pN. Log trước sửa dùng ID nguồn; không nối vào nhãn cuối chỉ bằng pN.

| pN nguồn | pN cuối | pp_id |
| --- | --- | --- |
| p29 | đã xóa | 634 |
| p30 | p29 | 85 |
| p31 | p30 | 306 |
| p32 | p31 | 621 |
| p33 | p32 | 749 |
| p34 | p33 | 327 |
| p35 | p34 | 635 |
| p36 | p35 | 122 |
| p37 | p36 | 413 |
| p38 | p37 | 189 |



Ảnh/pointcloud,sao lưu trước/sau và metadata kiểm chỉ lưu local,không commit lên fork. Không tạo diagnosis,verdict hay tagkhóa/nộp. Bộ57test nguyên bản đã đạt ở gói trước;F4 không sửa code,bộchấm hoặc tests. Kiểm F4 gồm so toàn bộ JSON trước/sau,220shapeCVAT,rule_base,cờ đủ6lô và cấu trúc log.
