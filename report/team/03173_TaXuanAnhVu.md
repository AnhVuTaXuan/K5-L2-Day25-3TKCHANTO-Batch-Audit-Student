> **Đính chính hiện hành:** xem [báo cáo bổ sung](../corrections/P2-QC-review/final/03173_TaXuanAnhVu.md). QC đã đủ 60 dòng; phán quyết trong gói bổ sung là đề xuất chưa được nhóm/Coach xác nhận. Coach không công bố đáp án T7 theo Minh. Nội dung bên dưới giữ nguyên ghi chép tại bản nộp cũ để truy vết, không dùng thay trạng thái hiện hành.

# Phiếu cá nhân · Day 25 — Tạ Xuân Anh Vũ (`03173` · `P1`)

> Nhóm `3TKCHANTO` · Lớp `K5-L2` · MSV đầy đủ `2A202603173`

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Tiết kiệm 60,0% công sửa (`4,4/11`) trên `s03f50`; `Car` gần tốt nhưng sót 2 `Cyclist` + 1 `Bus` | `Car` gần `< 25 m` (`pp_score ≥ 0,84`) ôm sát LiDAR; box xa/ít điểm (`26–53` điểm) lệch yaw hoặc thành box ma | Đã lưu `t1_final.csv` và hoàn tất `prelabel_report.md`; dùng làm cơ sở lập `audit_plan.md` |
| Lô của tôi ở vòng 1 (`lo1`, `lo2`) | `lo1` nghi `L-XY` dịch mặt bằng; `lo2` `L-NONE` (trống `pp_score`) | `batch_report.json`: `lo1` dịch `(-0,4; +0,3)` m tăng điểm `+49,0%`; `lo2` không chỉ số nào vượt ngưỡng | Chuyển P2 mở CVAT xác nhận `lo1` và kiểm tra ngẫu nhiên `lo2` |
| Lô của tôi ở vòng 2 (`lo5`, `lo6`) | `lo6` mắc lỗi cả lô `L-Z` (`+0,52..+0,56` m); dấu hiệu `L-YAW` trên `lo6` là cảnh báo nhầm | Trên CVAT side view `lo6`, `s01f43:p19` (`pp_id=996`) và `p10` (`pp_id=185`) đáy bay cao ~0,5 m; camera `s01f56:p6` (`pp_id=918`) đi đúng hướng | Chạy `fix_lot.py --dz -0.50` ra `lo6_fixed.json`, xác nhận `Car` `median_base` về `-1,73 m` |
| Lô của tôi ở vòng 3 (`lo3`, `lo4`) | `lo3` `L-NONE`, `lo4` đã sửa hết `L-SIZE` trên `Car` | QC trên `lo4_fixed`: `5/6` `Car` đạt `OK`, trung vị `4,04×1,74×1,49 m` (`54%` Bảng 4.3); `lo3` kiểm 11 box có `0` lỗi `E1` | Hoàn tất `qc.csv` (60/60 box) và chốt `Release` cho cả 6 lô |
| Một cảnh báo của script mà tôi cho là nhầm | `batch_rule_yaw` báo `L-YAW` cho `lo3` (`41,2%`) và `lo6` (`37,0%`) | Khi mở camera CVAT kiểm tra (`lo6` `pp_id=918` và `lo3` `s03f45:p2`), Cyclist hướng đúng chiều di chuyển thực tế trên làn đối diện | Ghi vào `script_note.md` và không xoay yaw cả lô |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `s03f50` `p8` (`pp_id=7`) ở T1 và `lo3` `s03f14:p16` (`#16`) | `p8` ở xa `39,2 m` chỉ có `26` điểm nhưng yaw bị đảo ngược 180° (`1,61 -> 4,74 rad`); `lo3` `#16` hơi ngắn (`l=3,73 m < 3,8 m`) | Luôn kiểm hướng yaw bằng camera với box xa/ít điểm |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:
- Ban đầu dựa vào cảnh báo `L-YAW` (`41,2%`) của script, tôi dự định giữ `lo3` ở trạng thái `Hold`; sau khi trực tiếp chấm 11 box `lo3` trong `qc.csv` (không thấy lỗi `E1`, `s03f45:p2` Cyclist `OK`, tỉ lệ lỗi chính `18,2%`), tôi đã đổi quyết định `lo3` thành `Release`. Tôi vẫn lưu ý tỷ lệ box ma `E6` đơn lẻ ở cự ly xa `25–45 m` xuất hiện rải rác trên nhiều lô cần báo cho đội model.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Lỗi một box là sai lệch đơn chiếc trên từng đối tượng riêng lẻ (như một box ma `E6` hoặc một xe bị che thiếu cờ `E8`), còn lỗi cả lô là cùng một độ lệch hệ thống lặp lại đồng loạt trên cả một class hoặc toàn bộ lô và thường sửa được bằng một phép biến đổi chung (`fix_lot.py`). Ví dụ mã **`L-Z`** ở `lo6`: trung vị `base - ground_z` của `Car` (`n=117`) là **`+0,518 m`** và `Cyclist` (`n=56`) là **`+0,555 m`** (với `70,3%` box dính cờ `E2`); chỉ cần chạy `batch_checks.py` trên `data/lo6/prelabel.json` là kiểm chứng được ngay.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Giữ phép sửa khi chỉ số cả lô trong `batch_report_sau_sua.json` hết cờ, trung vị khớp chuẩn/các lô cùng model, và mở trực quan trên CVAT ở **ít nhất 2 box khác** (chưa mở ở bước chẩn đoán) xác nhận cải thiện thật; hoàn tác nếu chỉ số xấu đi hoặc làm box đúng bị lệch. Ví dụ sửa `lo6` bằng `--dz -0.50`: `Car` `median_base` chuyển từ **`-1,23 m`** (`L-Z`) về **`-1,73 m`** (`L-NONE`, chuẩn `-1,74 m`), tổng cờ box toàn 6 lô giảm từ `509` xuống `448`, và kiểm tra chéo trên 10 box QC của `lo6_fixed` (như `s01f56:p30`, `s05f41:p25`) cho thấy không còn lỗi `L-Z`.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Nhóm bắt buộc chọn quyết định **`Hold`** (giữ nguyên `Hold` tới khi nộp) vì chưa đủ tối thiểu `8` box/lô để nghiệm thu QC, và ghi rõ lý do thiếu mẫu vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (cũng như giải thích trong `ket-qua/decision.md`).
