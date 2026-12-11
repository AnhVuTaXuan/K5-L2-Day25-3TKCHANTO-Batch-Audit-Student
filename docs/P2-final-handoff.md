# Bàn giao P2 hiện hành

Cập nhật sau khi nhận main d84b816 của P3. Kết quả mới nhất ở [P2-QC-after-P3.md](P2-QC-after-P3.md); lịch sử sửa F1–F4, hash và đổi pN ở [P2-applied-fixes.md](P2-applied-fixes.md).

## Phần vừa làm thêm

- Kiểm độc lập lo6_fixed:192 box chỉ giảmz0,54m, không đổi trường khác. Median Car−0,02215m/Cyclist+0,01467m khớp P3; chạy lại450cờ và báo cáo JSON khớp main. Không sửa thêm lo6 hoặc nhận lượt UI của P3 là lượt P2.
- Chấm21 dòng QC P2 trên mẫu hiện có:11lo3+10lo4. Mẫu đúng seed3TKCHANTO và hash của nguồn lo3/lo4. Camera/điểm local, phép chiếu calibration; không mở UI hoặc tăng lượtT4.
- lo3:2OK,1E1,2E3,1E4,4E6,1E8. lo4:6E3,3E6,1E8. Một E1 rõ ở lo3/s03f45:p2 pp277 chưa đủ suy xoay cả lớp. Năm E3chinh lo4 cho xe thật co nhỏ, cần nhóm chốt phương án sửa.
- Giữ nguyên mã/mức/identity/hash và nhận xét P3, ngoài bỏ cụm khai báo lặp khỏi note. Cả40 dòng đã chấm(P2=21, P3=19) hợp lệ canonical;20 dòng lo1/lo2 của P1 còn trống. QC lo3/lo4 phải rút/chấm lại nếu nhãn thay đổi.

## Nhãn và hồ sơ đã bàn giao trước

lo1 dịch142 Car(-0,4; +0,3)m và hạ riêng s05f39:p32 thêm0,7725m, hếtE2; classp32 còn cần xác nhận. lo2 egoTruck→Car. lo5 xóa box câypp634 và bậtoccluded pp186; cònE3phụ chiều rộng. File và bản sao CVAT48/49/50 đã khớp. Task gốc lo3/lo4 là46/47; API kiểm183/170 box khớp nguồn ở lượt trước. T5 cóTK-1, TK-2(P3), TK-3, TK-4; đóng góp P2 ở docs/P2-T5-contribution.md. Phiếu03129_DinhHuuMinh.md đã cập nhật QC, bộchấm giữ nguyên.

## Phần chưa thể chốt

- **Vòng3 lo6 của P2:** đã kiểm số liệu192 box; chưa mở hai box khác với mẫu chẩn đoán vì main có36 lượt nhưng thiếu logP1. P3 đã kiểm UI hai box theo bàn giao của P3, không ghi thành P2 đã xem. Đã hỏi số lượt P1 để đối chiếu trước thao tác tiếp.
- **QC cuối:**21 dòng P2 dùng đúng phiên bản hiện có, nhưng lo3/lo4 chưa được nhóm chốt. Nếu lo4 sửa, không giữ mẫu/hash cũ. Chờ20 dòng lo1/lo2 của P1 và quyết định sáu lô.
- **Audit nhóm:**36 lượt ghi trong repo(P2=17, P3=19), chưa phải tổng thật nếu P1 có mở chưa ghi. Còn5 dòng P3 trống mã, không tự điềnOK. Không mở thêmT4 trong lần này.
- **T7–T8:** chưa có đáp án Coach; không bịa câu tự đối chiếu hoặc phán quyết. model_defect_report.md, decision.md, diagnosis.json, slide/tag do P1 tổng hợp, chưa hoàn thành thay nhóm.

## Tin nhắn copy gửi nhóm

Minh (P2–03129) đã nhận main của Văn và làm tiếp:

1. Kiểm độc lập lo6_fixed: đủ 192 box, chỉ hạ z 0,54 m. Chạy lại đủ 6 lô còn 450 cờ, báo cáo khớp; lo6 hết L-Z, còn proxy yaw, chưa tự xoay.
2. Đã chấm 21 dòng QC P2 (11 lo3 + 10 lo4), đúng mẫu seed 3TKCHANTO và hash hiện có. lo3: 2 OK / 1 E1 / 2 E3 / 1 E4 / 4 E6 / 1 E8; lo4: 6 E3 / 3 E6 / 1 E8. Ca E1 lo3 s03f45:p2 rõ hướng đầu scooter, chưa đủ suy xoay cả lớp. Không sửa nhãn lúc chấm QC.
3. Giữ điểm chấm P3; hiện 40/60 dòng hợp lệ, còn 20 QC lo1/lo2 của P1. lo3/lo4 chưa chốt: nếu sửa tiếp phải rút/chấm lại; mọi hash/identity đang giữ nguyên. Gợi ý Rework tự động chưa phải quyết định nhóm.
4. Audit vẫn 36 lượt (P2=17, P3=19), chưa có log P1; còn 5 dòng P3 trống mã. Cần gộp tổng trước hai lượt lo6 của P2; không ghi lượt UI P3 thành P2. QC lần này không làm tăng lượt T4.
5. Nhờ nhóm chốt/sửa lo3/lo4, hoàn thiện 20 QC P1 và 5 mã audit còn trống, gửi log P1 cùng đáp án T7. Chi tiết tại docs/P2-QC-after-P3.md; phiếu và bàn giao P2 đã cập nhật. Chưa QC cuối/Release/tag khóa-nộp.
