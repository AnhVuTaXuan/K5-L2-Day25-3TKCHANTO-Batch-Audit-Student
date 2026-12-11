> **Đính chính hiện hành:** xem [báo cáo bổ sung](../corrections/P2-QC-review/FINAL-REPORT.md). QC đã đủ 60 dòng; phán quyết trong gói bổ sung là đề xuất chưa được nhóm/Coach xác nhận. Coach không công bố đáp án T7 theo Minh. Nội dung bên dưới giữ nguyên ghi chép tại bản nộp cũ để truy vết, không dùng thay trạng thái hiện hành.

# Báo cáo nhóm · Day 25

- **Mã nhóm và level:** `3TKCHANTO` · `K5-L2`
- **Phân công trong:** [TEAM.md](../../TEAM.md)
- **Dẫn chứng trong:** [thư mục bài nộp](../../ket-qua/)

## Bảng tổng hợp 6 batch

| Batch | Chẩn đoán ban đầu | Phép sửa giữ lại (`final_file`) | Kết quả QC (`qc.csv`) | Quyết định ban đầu (`lock-d25`) | Quyết định cuối (`submit-d25`) |
| --- | --- | --- | --- | --- | --- |
| lo1 | `L-XY` (dịch mặt bằng) | `lo1_fixed.json` (`142` Car dịch `(-0.4, +0.3)` m; `s05f39:p32` hạ `-0.7725` m) | 11 box: 0 `nang`, 3 `chinh` (`E6 3/11`, `0.273`) | Release | Release |
| lo2 | `L-NONE` | `lo2_fixed.json` (`s05f28:p26` ego `Truck -> Car`) | 9 box: 0 `nang`, 4 `chinh` (`E7 2/9`, `0.444`) | Release | Release |
| lo3 | `L-NONE` (cảnh báo nhầm `L-YAW` `41.2%`) | Giữ nguyên gốc (`""`) | 11 box: 0 `nang`, 2 `chinh` (`E6 2/11`, `0.182`; `0` lỗi `E1`) | Release | Release |
| lo4 | `L-SIZE` (135 `Car` bị co nhỏ) | `lo4_fixed.json` (`--class Car --scale-l 1.14 --scale-w 1.17 --scale-h 1.17 --keep-base`) | 10 box: 1 `nang`, 3 `chinh` (`E3 1/10`, `0.400`; `5/6` Car đạt) | Release | Release |
| lo5 | `L-NONE` | `lo5_fixed.json` (xóa cây `s01f40:p29`; bật `occluded` `s02f33:p11`) | 9 box: 0 `nang`, 3 `chinh` (`E6 2/9`, `0.333`) | Release | Release |
| lo6 | `L-Z` (`+0.52..+0.56` m toàn lô) | `lo6_fixed.json` (192 box `--dz -0.50` m) | 10 box: 1 `nang`, 3 `chinh` (`E6 3/10`, `0.400`) | Release | Release |

## Ngân sách và hiệu quả script

- **T1 (frame Day 24 `s03f50`):** sửa pre-label tiết kiệm **`60,0%`** công (`4,4/11`), kéo gần khoảng cách tới `day24_v1.csv` từ `7,0` xuống `4,6`.
- **Ngân sách mở box `opened=Y` trong `ket-qua/audit_log.csv`:** **`28 / 40` lượt** (`lo1`: 18, `lo2`: 5, `lo5`: 2, `lo6`: 3; dư `12` lượt).
- **Hiệu quả script `src/batch_checks.py`:** bắt chính xác cả 3 lô lỗi hệ thống (`lo1: L-XY`, `lo4: L-SIZE`, `lo6: L-Z`); sau sửa tổng cờ box toàn 6 lô giảm từ `516` xuống `396`. Chi tiết xem [script_note.md](../../ket-qua/script_note.md) và [model_defect_report.md](../../ket-qua/model_defect_report.md).

## Kết luận sau phản biện và điều nhóm bỏ sót

- **Giữ nguyên 6/6 quyết định `Release`:** không phát sinh `verdict_revised.json` vì không có lô nào còn lỗi lặp cả lô vượt `30%` trên mẫu QC cuối (`60/60` box hợp lệ).
- **Điều nhóm bỏ sót:** trong giới hạn ngân sách T4, nhóm tập trung xác nhận 3 lô lỗi lớn nên chưa mở hết camera cho các box cự ly xa `30–50 m` và lỗi lẻ `E6` (box ma) ở xa chỉ lộ rõ khi chấm 60 box QC (`qc.csv`).
