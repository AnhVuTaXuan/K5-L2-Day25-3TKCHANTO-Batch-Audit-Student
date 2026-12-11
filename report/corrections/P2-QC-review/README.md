# Đính chính P2 sau khi rà hồ sơ Lab25

Mốc gốc: main/submit-d25 `fe079d5`; lock-d25 `013af48`. Đây là bản đính chính bổ sung để nhóm đối chiếu, chưa thay bản nộp ở tag và chưa được Coach xác nhận tiếp nhận. Không đổi hoặc tạo lại tag.

## Đã áp dụng

Minh duyệt xóa bốn box qua chat: lo3/s05f24:p18 pp432; lo6/s01f43:p30 pp296; lo6/s01f43:p35 pp34; lo6/s01f56:p33 pp433. Chỉ xóa đúng bốn vật này, giữ nguyên mọi trường của box còn lại. lo3 có 182 box, lo6 có 189 box. Các lô khác không đổi. Xem approved-decisions.csv, fix_log.csv và box-id-map.csv. Không tự gán mã E4/E6 hoặc mức lỗi vào lời duyệt chỉ nói xóa nhãn.

Các file lo3_fixed.json và lo6_fixed.json ở thư mục này là nhãn sau sửa. Với các lô khác, dùng nhãn tương ứng trong ket-qua/ của commit gốc. Dữ liệu nguồn, ảnh camera, điểm LiDAR và thông tin đăng nhập không nằm trong commit này. Chưa nhập bản sửa vào CVAT.

## QC trên nhãn sau xóa

Mẫu 60 ID được rút lại theo seed 3TKCHANTO, tối thiểu 8/lô. 46 nhận xét trước được chuyển chỉ khi đúng vật theo pp_id và nội dung box không đổi; ghi nguồn trong note, không coi là lượt trực quan mới. Đã xem camera hiệu chuẩn và Top/Side điểm thô cho 14 box mới: chấm thêm 10 dòng gồm 2 OK, 1 E3 nhẹ, 1 E8 nhẹ và 6 E6 chính. Không tự xóa thêm sáu box E6 vì lần này chỉ kiểm QC.

Bốn dòng chờ Minh xác nhận A/B/C/D: lo4/s02f27:p26 pp973; lo4/s04f07:p7 pp79; lo5/s01f18:p16 pp559; lo6/s04f47:p11 pp200. Hai dòng cuối nghi là xe thu dữ liệu; chính sách cho phép nhãn ego không tự chứng minh hai box này đúng vật hoặc hướng. Chưa nhận câu trả lời cụ thể cho A/B/C/D, chỉ nhận Minh sẽ chốt riêng. Giữ trống code/level; không tự điền OK hoặc xóa thêm.

qc.csv có 56 dòng đủ mã/mức trong 60 dòng. Đây không phải 56 box đúng hoặc 60/60 nghiệm thu. lo3/s05f24:p18 mới là pp928, khác pp432 đã xóa. new-14-review.csv ghi kết quả riêng từng ca. prior-qc-provenance.csv giữ đối chiếu trước xóa để truy nguồn, không dùng pN/hash cũ làm danh tính nhãn mới.

## Audit và T7

audit_log.csv là danh sách hợp 47 bản ghi lịch sử, chưa phải 47 lượt thực đã xác nhận. Có 19 sự kiện P3 bị thiếu ở bản chốt; tám sự kiện P2 vẫn chưa xác minh nguồn, xem eight-pass2-provenance.csv. Không tự trừ tám dòng, không công bố ngân sách còn lại. Lần rà 14 box này là T6, thêm 0 lượt T4. Log cũ giữ nguyên lời ghi lịch sử; trạng thái chưa xác minh nằm trong bảng đối chiếu.

Minh xác nhận Coach không công bố đáp án T7. Tự phản biện: đủ dòng QC/gợi ý script không tự chứng nhận Release; phải khớp vật, phiên bản và bằng chứng sau sửa. Không nhận đã so Gold hoặc có phản biện với nhóm khác. Nghiệm thu lo6 −0,54 m không thay cho bản −0,50 m; bốn lượt T4 nghiệm thu lo4/lo6 vẫn cần đối chiếu nguồn và ngân sách. Không mở thêm T4 để giải quyết hồ sơ quá khứ.

## Cách dùng

Đây là bộ bổ sung trên nhánh correction/p2-qc-review, không phải thay thế file khóa trong ket-qua/. Không chạy gate nộp cũ rồi gọi bộ bổ sung này đã đạt toàn bộ: gate đó chấm các tệp ở đường dẫn nộp gốc. verification.json ghi kiểm mẫu/ID/hash và số dòng còn chờ. Chưa chứng nhận sáu lô Release. Cần Minh chốt A/B/C/D, xác nhận nguồn tám sự kiện audit và nhóm xác định cách tiếp nhận đính chính sau khóa.
