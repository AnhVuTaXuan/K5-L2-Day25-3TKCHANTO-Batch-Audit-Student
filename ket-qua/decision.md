# Quyết định cho 6 batch · Nhóm 3TKCHANTO

Seed QC: `random.seed("3TKCHANTO")` · lệnh: `python scripts/qc_sample.py draw data --group 3TKCHANTO --fixed ket-qua --out ket-qua/qc.csv` · số box: 60

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | `L-XY` (đã sửa) | 3/11 (`E6 3/11`) | 0 | `quy trình` | Dịch 142 `Car` `(-0.4, +0.3)` m + hạ `s05f39:p32`; `ti_le_loi_chinh = 0.273`; sau sửa `L-NONE` |
| lo2 | Release | `L-NONE` | 4/9 (`E7 2/9`) | 0 | `nhãn` | Không lỗi cả lô; sửa 1 ca `E4` (`s05f28:p26`); `ti_le_loi_chinh = 0.444`; `goi_y = Release` |
| lo3 | Release | `L-NONE` | 2/11 (`E6 2/11`) | 0 | `quy trình` | `qc.csv` kiểm 11 box có `0` lỗi `E1` (`s03f45:p2` Cyclist `OK`); `ti_le_loi_chinh = 0.182`; `goi_y = Release` |
| lo4 | Release | `L-SIZE` (Car, đã sửa) | 3/10 (`E3 1/10`) | 1 | `model` | 135 `Car` từ `3.54×1.49×1.27` m (`0%` Bảng 4.3) lên `4.04×1.74×1.49` m (`54%`); `5/6` Car QC `OK`; `goi_y = Release` |
| lo5 | Release | `L-NONE` | 3/9 (`E6 2/9`) | 0 | `model` | Không lỗi cả lô; xóa 1 box ma cây `s01f40:p29`, bật `occluded` `s02f33:p11`; `goi_y = Release` |
| lo6 | Release | `L-Z` (đã sửa) | 3/10 (`E6 3/10`) | 1 | `cảm biến` | Hạ 192 box `--dz -0.50`; `Car` `median_base` từ `-1.23` về `-1.73` m; hết `L-Z`; `goi_y = Release` |

Luật quyết định nhóm dùng: Giữ đúng luật trong `README.md` và `qc_sample.py summary` — mọi lô đều không có mã lỗi lặp vượt `30%` trên mẫu QC cuối (`nang + chinh`), các lô có lỗi cả lô (`lo1`, `lo4`, `lo6`) đã được sửa và xác minh sạch cờ cả lô nên chọn **Release** toàn bộ 6 lô.
