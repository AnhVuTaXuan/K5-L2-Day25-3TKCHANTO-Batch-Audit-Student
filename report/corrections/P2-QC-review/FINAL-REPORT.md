# Báo cáo đính chính tổng hợp cuối — Lab25 nhóm 3TKCHANTO

Hoàn thiện hồ sơ ngày 11/12/2026, đối chiếu nhánh `correction/p2-qc-review` tại `852f5b5`. Đây là báo cáo tổng hợp bằng chứng hiện có, không phải biên bản ba thành viên hoặc Coach đã ký duyệt. Nhãn/QC không đổi trong lần tổng hợp này.

## Kết quả hiện hành

QC đủ **60/60 dòng mã/mức**, đúng seed `3TKCHANTO`, hash và phạm vi tối đa 50 m; mỗi lô ít nhất 8 dòng. Script chạy lại cho **393 cờ quy tắc**, khớp flags và JSON hiện hành. Cờ không phải số box sai riêng biệt. Chỉ lo3 còn proxy L-YAW; lo6 hiện L-NONE, không dùng kết luận lo6 proxy cũ làm trạng thái hiện hành.

Đã áp dụng 9 phép xóa theo Minh: lo3=1, lo4=5, lo6=3; mọi trường của box còn lại giữ nguyên. C/D giữ theo xác nhận xe thu dữ liệu. D ghi E1 dựa trên `lidar_frame` KITTI-like +x forward trong metadata, lệch 91,9417°; giữ nhãn không có nghĩa mọi tiêu chí OK. Xem [quyết định duyệt](approved-decisions.csv), [bảng ID](box-id-map.csv) và [chứng cứ hướng](ego-heading-evidence.json).

| Lô | Box cuối | QC | Mã trong QC | Script hiện hành | Đề xuất nội dung | Nguyên nhân đề xuất |
| --- | ---: | ---: | --- | --- | --- | --- |
| lo1 | 220 | 10 | OK=4, E6=6 | L-NONE | Release | model |
| lo2 | 145 | 9 | E7=2, OK=4, E3=1, E2=2 | L-NONE | Release | nhãn |
| lo3 | 182 | 12 | OK=3, E3=3, E1=1, E6=4, E8=1 | L-YAW | Hold | model |
| lo4 | 165 | 10 | E8=3, E6=3, E3=3, OK=1 | L-NONE | Hold | quy trình |
| lo5 | 181 | 9 | E8=3, E6=5, OK=1 | L-NONE | Release | model |
| lo6 | 189 | 10 | OK=1, E8=1, E1=2, E6=6 | L-NONE | Hold | quy trình |

Ba Release và ba Hold ở bảng là **đề xuất có giải thích**, chưa phải phán quyết nhóm/Coach. Chi tiết [lot-assessment.csv](final/lot-assessment.csv). Hold lo4/lo6 do thiếu chuỗi nghiệm thu đúng phiên bản, không phải thiếu 8 mẫu. Lo3 Hold vì lỗi cả lô còn mơ hồ. Không chọn Rework chỉ vì bản gốc từng có lỗi hoặc một mã lỗi model xuất hiện nhiều lô. Không dùng quy tắc tổng lỗi <50% để quyết định.

## Nguồn và giới hạn QC

Theo reviewer ghi trong mẫu: P1=19, P2=33, P3=8. 19 dòng lo1/lo2 kế thừa nhận xét nguồn P1, không phải 19 lượt kiểm trực quan mới được xác nhận trong đợt này. 8 dòng P3 giữ từ cùng vật/phiên bản phù hợp; phần P2 gồm quan sát nguồn và các lần kiểm bổ sung. Chỉ chuyển nhận xét khi pp_id và toàn bộ nội dung box không đổi, không ghép theo pN đã đổi sau xóa. `reviewer` là vai ghi trong hồ sơ, không tự chứng minh cá nhân trực tiếp xem.

Mẫu đã chấm đủ không chứng minh mọi vật đúng; note ghi lỗi phụ và giới hạn class/yaw/occlusion. QC còn E6, E3, E8, E1 và E2. E6 xuất hiện ở 5/6 lô (lo1/3/4/5/6), nhiều ca cây/bụi, hỗ trợ giả thuyết lỗi model chung; chưa biến giả thuyết đó thành Gold. Không sửa thêm nhãn để làm đẹp mẫu. Xem [qc.csv](qc.csv), [lần14](new-14-review.csv), [lần11](new-11-review.csv), [lần9](new-9-review.csv).

## Audit: khôi phục lịch sử, không hợp thức hóa số lượt

Bản nộp có 28 dòng=P2 25+P1 3. Bản bàn giao có 36 dòng=P2 17+P3 19. Có17 dòng giống nguyên văn giữa hai nhánh, nên hợp lịch sử là 36+28−17=47 bản ghi. Danh sách hợp gồm P2 25/P3 19/P1 3; không có dòng trùng nguyên văn còn lại để tự khấu trừ. Giữ các lần mở lại hoặc khác vòng/phiên bản.

**47 là số bản ghi, chưa phải tổng phiên mở thực được xác nhận.** Không công bố 28/40 còn 12; cũng không lấy47−8=39 để nhận còn 1 lượt. Nếu 47 là 47 lượt riêng thì vượt 7, nhưng chưa đủ nguồn khẳng định trường hợp đó hoặc bỏ 8 dòng. Ba dòng P1 có nguồn nhập trong Git; chưa tự nhận mọi phiên do P1 trực tiếp thao tác.

Tám sự kiện xuất hiện ở `faeb179`, người nhập Git AnhVulead; commit author/giờ commit không thay cho người mở/giờ mở:

| Sự kiện | Box nguồn lo1 | Mã/mức lịch sử | Kết luận |
| --- | --- | --- | --- |
| S18 | s01f29:p33 | E7/chinh | Chưa xác minh phiên mở riêng |
| S19 | s01f29:p11 | E6/nang | Chưa xác minh phiên mở riêng |
| S20 | s01f29:p2 | E7/chinh | Chưa xác minh phiên mở riêng |
| S21 | s01f59:p21 | E7/chinh | Chưa xác minh phiên mở riêng |
| S22 | s01f59:p19 | E7/chinh | Chưa xác minh phiên mở riêng |
| S23 | s03f21:p19 | E2/nang | Chưa xác minh phiên mở riêng |
| S24 | s03f21:p4 | E7/chinh | Chưa xác minh phiên mở riêng |
| S25 | s03f49:p40 | E7/chinh | Chưa xác minh phiên mở riêng |

0/8 đủ chứng cứ xác nhận mở riêng; 0/8 đủ chứng cứ kết luận nhập nhầm; 8/8 chưa xác minh. Riêng pp122 có nguồn pass3 sau XY, không chứng minh pass2 riêng và không đủ để gộp. [Từng dòng](eight-pass2-provenance.csv), [sổ47 sự kiện](final/audit-event-ledger.csv).

19 sự kiện P3 phục hồi đủ: 7 ghi UI (5 chẩn đoán, 2 sau sửa −0,54m) và 12 kiểm local. Không gọi 19 là 19 lượt UI. Năm mã trống lịch sử được giữ nguyên: lo5/s01f18:p4,p3; lo6/s01f43:p2; lo3/s01f33:p6; lo3/s04f59:p2. Có nguồn QC cũ hỗ trợ E6 cho lo5:p3, nhưng không tự viết lại lịch sử hoặc gán OK cho bốn ca còn mơ hồ. Các dòng đó vẫn có opened=Y trong nguồn; QC hoàn tất không tự hoàn tất audit lịch sử.

## Nghiệm thu và phiên bản

- lo4: phép scale 135 Car1,14/1,17/1,17 giữ đáy được xác minh số học. Sau 5 phép xóa còn 165 box. Bốn quan sát P3/TK-2 nguồn là trước scale; fix_log gốc rechecked=N, chưa có hai sự kiện T4 sau scale đủ nguồn. QC T6 hiện hành không tự thay hai sự kiện này. Ví dụ TK-2 pp405 có nguồn camera trước sửa; các ví dụ mới pp255/726 chưa có nguồn tương ứng, không dùng làm bằng chứng nghiệm thu.
- lo6: P3 có hai ghi nhận UI pp918/pp500 trên−0,54m; bản chốt dùng−0,50m. P1 ghi hai ca chẩn đoán và một kiểm yaw, chưa chứng minh hai hậu kiểm độ cao độc lập. Không suy rằng số học chênh 0,04 m chứng nhận bản cuối. Sau 3 phép xóa còn 189 box; QC đủ và script L-NONE không tự xác nhận nghiệm thu T4 đúng bản.
- Các đợt rà bổ sung là T6 hoặc đối chiếu hồ sơ, thêm 0 lượt T4. Không đổi tên một lượt T4 thành QC để tránh ngân sách, không mở thêm để dựng lại bằng chứng quá khứ.

Bảng nguồn: [acceptance-evidence.csv](final/acceptance-evidence.csv). Những phiên mở đã xảy ra ngoài hồ sơ chỉ có thể được người thực hiện/bàn giao gốc xác nhận; không tìm thấy nguồn không chứng minh phiên chưa từng xảy ra.

## Phần việc và báo cáo cá nhân

- P1/Vũ: nguồn T1, kế hoạch/script/báo cáo batch, nhánh khóa và bảng quyết định cũ; có bảng rà độc lập nêu bất nhất audit/QC. Không biến tác giả commit thành người trực tiếp mở 8 box P2.
- P2/Minh: kiểm độc lập, gói sửa lo1/lo2/lo5 và hạ riêng p32 đã duyệt, QC lo3/lo4 nguồn; các phép xóa bổ sung được Minh duyệt, kiểm QC cuối và tổng hợp. Không nhận đã nghiệm thu T4 lo6 −0,50m chỉ vì đã kiểm QC.
- P3/Văn: 19 sự kiện và 19 QC lịch sử, lo6 −0,54m với hai lượt UI nguồn, bằng chứng lo4 trước scale và TK-2. Không chuyển thành lời Văn đã xem −0,50m hoặc đã đồng ý các đổi QC của P1.

Phụ lục có đủ 3 câu exit ticket mỗi vai, viết từ nguồn hồ sơ, không phải lời ký xác nhận mới: [P1](final/03173_TaXuanAnhVu.md), [P2](final/03129_DinhHuuMinh.md), [P3](final/03058_TranAnhVan.md).

## T7 và tự phản biện

Minh xác nhận Coach không công bố đáp án T7. Thay “chờ đáp án” bằng “không có đáp án công bố”; không ghi đã so Gold hoặc đã phản biện với nhóm khác. Điều chỉnh cách kết luận: đủ 60 dòng QC không chứng nhận 6 Release; cảnh báo proxy không chứng minh mọi Cyclist ngược hướng; nhiều điểm không bảo đảm đúng vật; nghiệm thu phải khớp phiên bản. Các số 30.678/45.707 là tổng lượt điểm footprint, không phải điểm trung bình mỗi box hoặc số điểm duy nhất.

## Phạm vi hoàn tất và điều kiện chốt bài

Báo cáo tổng hợp, phụ lục cá nhân và bộ QC hiện hành đã hoàn thiện theo nguồn sẵn có. Không tự chứng nhận toàn bộ bài đã được nhóm/Coach nghiệm thu. Còn 3 việc tiếp nhận/xác nhận: nguồn 8 sự kiện và ngân sách; nguồn T4 lo4/lo6 đúng phiên bản; cách Coach tiếp nhận đính chính sau khóa. Chỉ bổ sung nguồn còn thiếu, không yêu cầu làm lại toàn bộ.

Theo SUBMISSION.md, tag chỉ đặt một lần và không sửa tệp đã khóa. Báo cáo này cùng nhãn/QC bổ sung ở nhánh riêng; không đổi main/tags, không thay đường dẫn `ket-qua/` khóa, không nộp LMS hoặc gửi Coach. Chạy gate trên đường dẫn nộp gốc không chứng minh gói bổ sung được chấp nhận. Đề xuất phán quyết nằm trong tệp riêng, không giả lập `verdict_revised.json` sau phản biện.

Xem [kiểm tra cuối](final/final-checks.json), [mục cần xác nhận](final/OPEN-ITEMS.md) và [tin nhắn gửi nhóm](final/TIN-NHAN-BAN-GIAO.txt).
