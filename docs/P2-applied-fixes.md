# Kết quả áp dụng gói sửa đã duyệt

Ngày 11/12/2026, Minh duyệt F1/F2/F3. Ba file trong ket-qua đã áp đúng các hash ứng viên được duyệt; không đổi nhãn nguồn data/. Đồng bộ vào các bản sao CVAT máy Minh, owner ongbin123: task48/job47 lo1, task49/job48 lo2, task50/job49 lo5. Đọc lại toàn bộ546cuboid còn lại qua API: hình học, class, occluded và mọi thuộc tính khác khớp nhãn cuối. Không điều khiển chuột/bàn phím desktop, không sửa task gốc trên máy Vũ/Văn. Các task này vẫn là bản sao kiểm, chưa đánh dấu job hoàn tất.

| Gói | Đã áp | Kiểm phạm vi |
| --- | --- | --- |
| F1 lo1 | 142Car dịch(-0,4;+0,3)m | Tổng220box;78box lớp khác giữ nguyên; mọi z/yaw/LWH/pp_id giữ nguyên. |
| F2 lo2 | s05f28:p26 Truck→Car | Tổng145box; chỉ đổi class1box. LWH3,9243×1,8963×1,5464m trong khoảng Car; API ánh xạ thuộc tính sang đúng label Car. |
| F3 lo5 | Bỏ pp_id634 tại nguồn s01f40:p29; đặt occluded=True cho pp_id186 s02f33:p11 | 182→181box; chỉ bỏ1box và đổi1cờ; mọi hình học và trường khác giữ nguyên. |

## Kiểm sau sửa

Chạy lại src/batch_checks.py đủ6lô với --fixed ket-qua. Tổng cờ box516→510. lo1/lo2/lo5 đều L-NONE. lo3 vẫn L-YAW,lo4 L-SIZE,lo6 L-Z và L-YAW: ba lô này chưa có nhãn sửa trong lần chạy này nên vẫn dùng nguồn gốc. batch_report_sau_sua.json là ảnh chụp trạng thái hiện tại, phải chạy lại khi nhận lo4/lo6 sau sửa. Giữ batch_report.json và flags.csv ban đầu, cờ sau sửa lưu local để không lẫn phiên bản.

Hai box kiểm lo1 dưới đây khác ba box dùng chẩn đoán E7. Kiểm bằng ảnh camera nguồn và biểu đồ BEV/side điểm thô local; đồng bộ CVAT được kiểm bằng API, chưa xác minh hình ảnh qua UI. Tính bảo thủ thêm2lượt opened=Y trong audit.

| Ca sau sửa | Điểm footprint trước→sau (cùng ngưỡng P1) | Kết luận |
| --- | --- | --- |
| s01f29:p2,pp_id122 | 533→951; điểm trong cuboid547→965 | Xe sedan trắng ở cam01; footprint ôm mặt sau và bên tốt hơn. Base−mặt đỡ+0,0436m; LWH trong bảng. OK theo tiêu chí đã kiểm. |
| s05f39:p32,pp_id931 | 76→506; điểm trong cuboid45→380 | XY tốt hơn; còn E2chinh: đáy−1,0333m, lớp đường phẳng thấy trên side−1,8058m, lệch+0,7725m. Trước sửa đã+0,7704m, z/h không đổi. Camera01/03 chiếu về vùng xe buýt/che khuất nên chưa xác nhận độc lập class Car. Không sửa thêm class hoặc z. |

Giữ phép dịch theo gói đã duyệt vì không có bằng chứng lỗi độ cao mới do XY; chưa nghiệm thu toàn bộ box hoặc Release lô. Ca E2 tồn tại từ trước và E3 phụ lo5(W1,6548m) còn trong bàn giao. Không tự hạ z cho ca p32 khi chưa xác nhận đầy đủ vật/class.

## Log và ngân sách

audit_log có16sự kiện P2:lo1=9,lo2=5,lo5=2. Bảy dòng lịch sử fixed=Y ứng với6box nguồn khác nhau (Truck có2lượt); chỉ đánh dấu lỗi chính đã xử lý. Các E3 và E2 còn lại fixed=N. Hai dòng mới là pass3; không đổi class lịch sử Truck thành Car để giữ đúng quan sát trước sửa. fix_log gồm5tham số/thao tác; hai dòng dx/dy áp cùng142Car, không cộng thành284box. rechecked=Y chỉ cho kiểm phạm vi/API và kiểm XY được mô tả ở đây, không có nghĩa QC đã đạt.

Hai lượt lo1 sau sửa do P2 thực hiện thay phần kiểm dự kiến P3 trên máy Vũ theo yêu cầu tiếp tục độc lập; không ghi P3 đã xem. Nếu P3 chưa dùng2lượt này, cơ sở34+5phát sinh vẫn39. Nếu đã dùng thì phải cộng cả hai lượt thực tế, không xóa lịch sử để ép≤40. Chưa có audit P1/P3 nên chưa xác nhận tổng nhóm. Không mở thêm box T4 trong lần này.

## SHA256 phiên bản cuối

Hash tệp trong bảng dưới là bản Windows CRLF khớp bytes ứng viên được duyệt; Git tự chuẩn hóa thành LF. Nội dung JSON và lot_sha256 của QC không thay đổi theo kiểu xuống dòng. lot_sha256 được lab tính riêng từ JSON frames chuẩn hóa.

| Lô | SHA256 tệp | lot_sha256 cho QC |
| --- | --- | --- |
| lo1 | fef23719cd4fbee0d222a7268221c6dc5d629aa235d5b893150aa80d305c426a | 996bb93666f8c3c6030ffeabdd27a85df432afbb1a177ec1506b178bb7ab8f86 |
| lo2 | 8b6b48783d37e5a7e374343145c64833f131e68cf69b05e68361b559f60b235c | 61c07a1fbbaf80517433ff18aef8ec8522a9210a1491c9bdf4447b1120a3daa4 |
| lo5 | 52e61f5e37c9e63c3b553827d107a97de9d80d7fb6a03196e4e435a09233831d | 66c8282d87b0470989bafa6e7db578ba6c0fea0c3451578659dbe263c41fa576 |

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

Sao lưu annotation CVAT trước/sau và các biểu đồ kiểm chỉ lưu trong local/minh/approved_20261211, không commit ảnh hoặc dữ liệu LiDAR. Chưa rút/chấm QC cho các nhãn này, chưa tạo diagnosis, verdict hay tag khóa/nộp.

SHA256 của tệp LF lưu trên Git:

| Lô | SHA256 trên Git |
| --- | --- |
| lo1 | 947ddd368482a37de122da0a9a20e235e1808ecafcadd582d3ca9cf7d196570c |
| lo2 | 73de38e7585a9eb141e54c7c8096583297700ab5fd426809dce51d990e7b15a6 |
| lo5 | 26264c0305602f780b133a99e36df5c8920a86468e17853405879659518f60fa |

Kiểm cuối:57test nguyên bản đạt; audit16sự kiện hợp lệ, giữ nguyên identity/class/code của14sự kiện trước;5dòng fix_log đúng cấu trúc; Git diff --check đạt. Không sửa grader/tests.
