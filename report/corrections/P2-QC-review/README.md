# Bản tổng hợp cuối

Bắt đầu từ [FINAL-REPORT.md](FINAL-REPORT.md): báo cáo hiện hành, QC60/60, phụ lục3vai và các mục còn cần xác nhận. Đây là báo cáo tổng hợp hoàn thiện theo nguồn, chưa phải biên bản nhóm/Coach duyệt toàn bộ bài. Các phần bên dưới giữ để truy vết lịch sử.

---

# Đã kiểm đủ 9 dòng QC còn thiếu — trạng thái hiện hành

Đã chấm đủ 9 dòng trên đúng nhãn sau xóa E/F/G: 1 OK, 2 E3 nhẹ, 3 E6 chính, 2 E1 chính và 1 E8 nhẹ. Bộ qc.csv hiện có đủ 60/60 dòng mã/mức hợp lệ, đúng seed 3TKCHANTO và hash từng lô; pending-current-qc.csv không còn dòng chờ. Đây là 60 dòng đã chấm, không phải 60 box đúng hoặc sáu lô đã được Release. Các giới hạn quan sát còn ghi trong từng note.

Không xóa/sửa thêm nhãn trong lần rà này. Lo3/lo4/lo6 vẫn có 182/165/189 box. Những box được chấm E6 vẫn tồn tại trong nhãn, vì kiểm QC ghi nhận lỗi, không phải tự động xóa mọi box sai. Giữ nguyên bộ nhãn thì không cần rút lại mẫu. Nếu nhóm tiếp tục sửa nhãn, phải xử lý lại mẫu/hash theo quy định.

## D đã được chấm bằng căn cứ mới

Minh đã xác nhận D là xe thu dữ liệu và giữ nguyên. Trước đây thiếu căn cứ chốt hướng; lần này đối chiếu trực tiếp calib.json, mục s04.meta_info.lidar_frame ghi x forward,y left,z up (KITTI-like). Đây là hệ tọa độ dữ liệu thực, khác minh họa VF trong README. Hướng ego tham chiếu là +x, không phải -y.

D pp200 có yaw4.6785rad=268.05830°, lệch ngắn nhất91.94170° so với +x, vượt ngưỡng E1 >90°. Ghi E1/chinh mà không đổi class hoặc xoay box. Ca gần cảm biến lo6/s01f43:p25 pp400 chứa tâm camera gắn trên xe và khớp vùng ego; yaw2.998rad=171.77275°, ghi E1/chinh, kèm giới hạn nhận dạng trong note. ego-heading-evidence.json chứa số liệu dẫn xuất; ảnh phân tích chỉ ở local, không đẩy ảnh/điểm/calib gốc.

## Còn gì ngoài QC

- Chưa xác minh nguồn 8 sự kiện audit mang P2; danh sách hợp 47 bản ghi chưa phải số lượt mở thực đã chốt. Không tự trừ ngân sách.
- Cần nguồn nghiệm thu T4 vòng 3 đúng phiên bản lo4 sau scale và lo6 -0,50m. Các lượt QC không tự thay thế nguồn nghiệm thu này.
- Bộ này là đính chính trên nhánh riêng; main và tags khóa/nộp giữ nguyên. Nhóm cần xác định cách tiếp nhận đính chính sau khóa. Coach không công bố đáp án T7 theo Minh, không còn chờ đáp án hoặc tự tạo Gold.

Đã hết dòng QC trống trong bộ hiện hành. Quyết định Hold/Rework/Release của nhóm cần dựa trên lỗi tồn dư và các mục hồ sơ còn thiếu, không suy từ việc đủ 60 dòng. Chưa đồng bộ bản sửa vào CVAT hoặc tự nhận đã thay bài nộp.

Các phần dưới là lịch sử trước lần kiểm này, giữ để truy vết. Khi trạng thái khác nhau, dùng phần hiện hành ở trên.

---
## Lịch sử trước lần rà 9 dòng

# Đã áp dụng duyệt xóa E/F/G

Minh duyệt “E F G xóa cả”. Đã xóa đúng lo4/s04f07:p2 pp698, lo4/s04f07:p25 pp763 và lo4/s05f09:p4 pp673 theo thứ tự trước sửa. Không suy thêm mã lỗi/mức từ lời duyệt. lo4 từ 168 còn 165 box; tất cả trường của box còn lại giữ nguyên. C/D vẫn giữ nguyên theo xác nhận xe thu dữ liệu trước đó.

Tổng cộng 9 phép xóa đã duyệt qua các lần đính chính: lo3 xóa1, lo4 xóa5, lo6 xóa3. Nhãn hiện có: lo3 182, lo4 165, lo6 189. Fix log, quyết định duyệt và bảng đổi pN theo pp_id đã được cập nhật. Không mở thêm T4, không sửa CVAT.

Mẫu QC rút lại theo đúng seed 3TKCHANTO trên nhãn mới: 60 dòng, 51 dòng đủ mã/mức và 9 dòng còn thiếu. Chỉ chuyển nhận xét khi cùng vật và nội dung box không đổi; không dùng pN cũ hoặc tự chấm OK cho mẫu mới. Xem pending-current-qc.csv. E/F/G đã được giải quyết bằng xóa; trạng thái chờ trong các phần lịch sử bên dưới không còn áp dụng cho ba vật này. D đã duyệt giữ nhưng hạn chế bằng chứng hình học/hướng vẫn được ghi trong note.

Bản đính chính ở nhánh riêng, main và tags khóa/nộp giữ nguyên. Tám sự kiện audit P2 vẫn chưa đủ nguồn; không tự trừ ngân sách hoặc nhận đã hoàn tất toàn bộ QC. Chưa chứng nhận sáu lô Release.

---
## Lịch sử trước khi duyệt E/F/G

# Rà 11 dòng QC còn thiếu — cập nhật hiện hành

Đã xem lại đủ 11 dòng QC trên bộ nhãn sau xóa A/B. 7 dòng được chấm thêm: 1 OK, 1 E3 nhẹ, 2 E6 chính, 3 E8 nhẹ. Không sửa hoặc xóa thêm nhãn trong lần này; chỉ cập nhật kết quả QC và trạng thái bằng chứng. Hai box E6 là nhận xét QC, không phải phép xóa đã được duyệt.

qc.csv hiện giữ đúng 60 ID/seed/hash, có 56 dòng đủ mã/mức, 4 dòng chưa hoàn tất. new-11-review.csv chứa nguồn nhận xét và giới hạn từng ca; pending-current-qc.csv là danh sách hiện hành:

| Ca | ID hiện hành | Còn thiếu |
| --- | --- | --- |
| E | lo4/s04f07:p2, pp698 | Ghép đúng vật trước khi phân xử lệch tâm E7 hay box không có vật E6. |
| F | lo4/s04f07:p25, pp763 | Cyclist bị hàng rào che; chưa xác định vật tương ứng. |
| G | lo4/s05f09:p4, pp673 | Vùng chiếu xe xa chồng xe gần; chưa đủ bằng chứng xác định vật. |
| D | lo6/s04f47:p11, pp200 | Minh đã xác nhận xe thu dữ liệu và giữ nguyên; chỉ còn thiếu kiểm hình học/hướng, không chờ duyệt lại việc giữ. |

Đã mở ảnh local cho Minh xem E/F/G, chưa có quyết định cụ thể ở thời điểm ghi bản này. Đối với Car lo4/s02f27:p26 pp803, E3 dựa vào chiều dài 3,5452 m ngoài Bảng4.3 dưới nhãn Car hiện có; note giữ giới hạn nhận dạng vật, không nhận toàn bộ box đã nghiệm thu. pp803 không phải pp973 đã xóa ở cùng pN trước đổi thứ tự.

Tổng nhãn giữ nguyên: lo3 182, lo4 168, lo6 189. C/D giữ theo quyết định trước. Lần này thêm 0 lượt T4. Main và các tags nộp/khóa không thay; bản này là bổ sung trên nhánh correction/p2-qc-review, chưa đồng bộ CVAT và chưa chứng nhận sáu lô Release. Tám sự kiện P2 trong audit vẫn chưa xác minh nguồn; không tự chốt ngân sách. Coach không công bố đáp án T7 theo xác nhận Minh.

Số 56/60 là số dòng đủ mã/mức, không phải 56 box đúng; mỗi note nêu tiêu chí đã kiểm và giới hạn còn lại. Các trạng thái QC cũ ở lịch sử bên dưới không thay trạng thái hiện hành này.

---
## Lịch sử trước lần rà 11 dòng

# Cập nhật quyết định A/B/C/D — bản đính chính bổ sung

Minh duyệt xóa A (lo4/s02f27:p26 pp973) và B (lo4/s04f07:p7 pp79). Đã xóa đúng hai box này bằng công cụ sửa của đề, mọi trường của box còn lại giữ nguyên. lo4 từ 170 còn 168 box.

Minh xác nhận C (lo5/s01f18:p16 pp559) và D (lo6/s04f47:p11 pp200) là xe thu dữ liệu, giữ nguyên nhãn và hình học. Không tự coi quyết định giữ là OK mọi tiêu chí: C vẫn có chiều rộng 1,6762 m dưới ngưỡng Car 1,7 m; D chưa xác minh độc lập hướng/độ khớp do camera không thấy tâm box. Không sửa kích thước hoặc hướng ngoài phạm vi duyệt.

Bộ hiện hành dùng lo3_fixed.json, lo4_fixed.json và lo6_fixed.json trong thư mục này; lo1/lo2/lo5 dùng bản trong ket-qua/ ở fe079d5. Tổng cộng đã xóa 6 box theo hai lần Minh duyệt. Xem approved-decisions.csv, fix_log.csv và box-id-map.csv; mọi pN nguồn được giữ để truy vết theo pp_id.

Mẫu QC đã rút lại đúng seed trên nhãn mới: 60 dòng, 49 dòng có mã/mức hợp lệ, 11 dòng chưa chấm/thiếu tiêu chí; xem pending-current-qc.csv. Nhận xét chỉ chuyển khi cùng pp_id và nội dung box không đổi. Không tự điền OK vào mẫu mới. new-14-review.csv là lịch sử lần kiểm 14 box trước đợt xóa A/B, trạng thái A/B/C/D đã được bổ sung. Cần phân biệt ID mẫu hiện hành với ID trước khi xóa.

Log audit hợp giữ 47 bản ghi lịch sử, chưa phải số lượt mở thực được xác nhận; 8 sự kiện P2 vẫn chưa đủ nguồn. Lần cập nhật này thêm 0 lượt T4. Coach không công bố đáp án T7 theo xác nhận Minh. Chưa chứng nhận sáu lô Release. Main và các tag khóa/nộp giữ nguyên; bản đính chính trên nhánh riêng, chưa đồng bộ CVAT hoặc được Coach chấp nhận thay bản nộp.

Chi tiết phương pháp và trạng thái trước cập nhật ở phần lịch sử bên dưới. Khi khác với phần hiện hành ở trên, dùng phần hiện hành.

---
## Lịch sử trước khi duyệt A/B/C/D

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
