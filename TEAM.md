# TEAM · Day 25

- Mã nhóm: 3TKCHANTO
- Lớp: K5-L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03173 | Tạ Xuân Anh Vũ (2A202603173 - Nhóm trưởng) | P1 | Chủ trì T1, T2 (`audit_plan.md`), T3 (`batch_checks.py`, `script_note.md`), máy chung 6 lô, chạy `fix_lot.py` & tổng hợp `audit_log.csv`/`fix_log.csv`, khung T5 (`model_defect_report.md`, `tickets`), T6 (`decision.md`, `diagnosis.json`), giữ task `lo1-lo2`, `present.pdf`, `group_report.md` & các mốc Git |
| 03129 | Đinh Hữu Minh (2A202603129) | P2 | Giữ task CVAT `lo3-lo4`, T4 đọc script `lo3-lo4` (V1), mở box & đối chiếu camera `lo1-lo2` (V2), xác minh sau sửa `lo5-lo6` (V3), gửi bằng chứng ticket, chấm phần QC `lo3-lo4`, làm phiếu cá nhân & exit ticket |
| 03058 | Trần Anh Văn (2A202603058) | P3 | Giữ task CVAT `lo5-lo6`, T4 đọc script `lo5-lo6` (V1), mở box & đối chiếu camera `lo3-lo4` (V2, gồm check camera Cyclist `L-YAW`), xác minh sau sửa `lo1-lo2` (V3), gửi bằng chứng ticket, chấm phần QC `lo5-lo6`, làm phiếu cá nhân & exit ticket |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 (Vũ - Nhóm trưởng) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P1 (Vũ) chủ trì chạy & tổng hợp; P2/P3 rà soát |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P1 (Vũ) tổng hợp file từ log mở box CVAT của P1, P2, P3 |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P1 (Vũ) rút/tổng hợp `qc.csv` & viết `decision.md`; P1/P2/P3 mỗi người chấm ~20 box trên 2 task máy mình |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P1 (Vũ) kiêm nhắc giờ, tên tệp, `present.pdf` & các mốc Git |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
