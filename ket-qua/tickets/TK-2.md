# TK-2 · Car lo4 bị co nhỏ theo cả ba chiều

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** 135 Car có trung vị dài/rộng/cao khoảng 3,540 × 1,486 × 1,274 m; 0/135 box nằm trọn Bảng4.3. Cyclist có trung vị 1,901 × 0,684 × 1,769 m và 29/30 box nằm trong bảng, nên dấu hiệu tập trung ở Car.
- **Bằng chứng:** `batch_report.json` và `batch_report_sau_sua.json`; 4 dòng P3 của lo4 trong `audit_log.csv`. AI xem camera và điểm thô local theo uỷ quyền P3, không phải lượt mở UI trên máy Minh. Ca `s04f27:p7` là sedan đen thật trong cam05/06: box Side cắt qua phần mái, một phần cụm điểm phía rộng vượt cạnh box; LWH 3,9191 × 1,5734 × 1,2291 m.
- **Ví dụ:** lo4 `s04f27:p7`, pp_id405. Đã kiểm thêm `s02f27:p12` (pp_id13), `s04f27:p9` (pp_id416), `s04f27:p11` (pp_id877). p12/p9 gần vùng ego nên không dùng làm ví dụ xác nhận Car bằng camera; p11 chỉ có16 điểm và bị hàng rào che. Không biến bốn box này thành bốn xác nhận camera độc lập.
- **Tác động:** dấu hiệu co nhỏ trên 135 Car; box hụt bề mặt vật có thể làm sai kích thước huấn luyện và giảm khả năng bao phủ. 30 Cyclist là đối chứng thống kê, chưa mở thêm box Cyclist ngoài ngân sách.
- **Đề nghị:** kiểm tra hậu xử lý kích thước riêng Car; ước lượng hệ số bằng điểm xe và đối chứng, thử trên bản sao, đo trước/sau và mở ít nhất2 box khác. Không dùng tỷ lệ Car/Cyclist làm hệ số sửa trực tiếp.
- **Đã làm:** đã kiểm4 box và ghi bằng chứng; chưa sửa lo4, chưa tạo lo4_fixed.json, chưa chốt quyết định cuối.
