# Kết quả kiểm thử

| Ngày | Lý do | Nơi chạy | Kết quả |
| --- | --- | --- | --- |
| 28/12/2026 | Kiểm kê trước khi viết module | Codex, Chrome máy tính và Android ảo | Thân trang home hết Odoo, còn ở những chỗ quanh nó (bảng phạm vi trong README) |
| 28/12/2026 | Viết 1.0.0 | Database mới; bản nâng từ `jshp_bot_branding` 1.1.1; bản có `vietnamese_translations` | 15/15 test tự động ở cả ba |
| 28/12/2026 | Tắt phần thay chữ để thử độ nhạy của test | Database mới | Test báo hỏng đúng chỗ |
| 28/12/2026 | Bấm thử nhóm H, tiếng Việt và tiếng Anh | Chrome 159 máy tính, thêm một lượt cỡ màn hình 390×844 | 10/10 đạt; H07, H10 chỉ làm tiếng Việt |
| 28/12/2026 | Bấm thử nhóm P, tiếng Việt | Android 17 ảo, Chrome 145 | 6/6 đạt |
| 28/12/2026 | Gỡ module | Bản nâng từ 1.1.1 | Tab, chân trang, "Trong Odoo" về như cũ, không sót view |
| 28/12/2026 | Thêm hộp báo lỗi, quyền truy cập, nhập dữ liệu, form liên hệ, kênh chung, email | Database mới; bản nâng từ `jshp_bot_branding` 1.1.1 có `vietnamese_translations` | 28/28 test tự động ở cả hai |
| 28/12/2026 | Tắt phần thay chữ để thử độ nhạy của test | Database mới | 24/28 test báo hỏng; bốn test còn lại chỉ canh những chỗ không được đổi |
| 28/12/2026 | Bấm thử nhóm L, tiếng Việt và tiếng Anh | Chrome 159 máy tính; L01–L04, L06 thêm một lượt cỡ 390×844 | 11/11 đạt; L10 chỉ làm tiếng Việt |
| 28/12/2026 | Bấm lại H01–H06, H08, H09 sau khi thêm nhóm L, E | Chrome 159 máy tính, tiếng Việt và tiếng Anh, thêm cỡ 390×844 tiếng Việt | Đạt |
| 28/12/2026 | Nhóm E, tiếng Việt và tiếng Anh | Gửi thật vào máy chủ thư giả trên máy dev, 20 thư; mở nút trong thư mời | 5/5 đạt |
| 28/12/2026 | Gỡ module | Database mới | Email, hộp báo lỗi, chân trang về như Odoo gốc, không sót view |
| 28/12/2026 | Đổi năm câu: "Trong hệ thống" và chú thích, trang mất mạng, "Welcome to JSHP!", "Cài đặt ứng dụng JSHP" | Database mới; bản nâng từ `jshp_bot_branding` 1.1.1 có `vietnamese_translations` | 28/28 test tự động ở cả hai |
| 28/12/2026 | Bấm H05–H07, H11, L01 với câu mới | Chrome 159 máy tính, tiếng Việt và tiếng Anh, thêm cỡ 390×844 tiếng Việt | Đạt |
| 28/12/2026 | Bấm lại H01–H04, H08, H09, L02–L09, L11 vì có sửa phần hiển thị tin nhắn | Chrome 159 máy tính, tiếng Việt và tiếng Anh | Đạt |
| 28/12/2026 | Hai test hộp thoại chập chờn vì mở hộp trước khi màn hình đầu tiên hiện, Odoo đóng mất. Cho test đợi | Cho màn hình đầu tiên hiện chậm 0–0,3 giây, chạy lặp | Bản cũ hỏng 5/13 lượt, bản mới đạt 26/26 |

Chưa thử: iPhone (I01), Firefox, điện thoại thật qua HTTPS, nhóm L trên máy Android ảo, P02 và P04 với câu mới trên máy Android ảo (đã xem câu mới ở cỡ 390×844), xem email trong Gmail hoặc Outlook.

Làm khác kịch bản:

- H07: tắt service worker bằng lệnh thay cho đóng trình duyệt.
- H11: Chrome ẩn không hiện hộp hỏi cài, chỉ kiểm được là bấm Cài đặt thì có gọi hộp đó.
- H10: đọc trang mất mạng mà trình duyệt đã cất, trước và sau khi cài module.
- P01: menu người dùng và nút giọt nước xem trên Chrome máy tính ở cỡ 390×844, không xem lại trên máy ảo.
- L05: đăng xuất bằng lệnh trên cùng một tab, không dùng tab thứ hai.
- L11: đọc tên và biểu tượng mà trang gửi cho hệ điều hành, không nhìn thông báo thật trên màn hình.
- E01–E05: gọi bằng `odoo-bin shell` rồi đọc thư nhận được, không bấm nút trên màn hình.

## Ghi nhận

- Vừa khởi động lại Odoo mà bấm Đăng nhập ngay trong giây đầu thì có thể không ăn, phải bấm lại. Odoo không có module JSHP nào cũng vậy.
- Ứng dụng tên "Odoo" cài từ trước vẫn nằm trên màn hình chính, cạnh biểu tượng JSHP mới.
- Tải lại home đúng lúc mất mạng thì trang trắng. Lỗi có từ trước, do `web_responsive`: database không có module JSHP nào cũng vậy, bỏ `web_responsive` thì home vẫn mở được. Đóng trình duyệt rồi mở lại thì trang mất mạng hiện đúng.
- Database có app Website: tab ghi "Login | My Website" theo tên website; chân trang không còn dòng "Powered by".

## Chỗ còn hiện "Odoo"

| Chỗ | Hiện gì | Vì sao để lại |
| --- | --- | --- |
| Phần kỹ thuật của hộp báo lỗi | Đường dẫn file như `odoo/http.py` | IT cần để tìm lỗi |
| Trang xác thực hai yếu tố, email báo đổi mật khẩu, màn nhập dữ liệu | Liên kết mở tài liệu odoo.com | Chữ trên liên kết không nhắc Odoo, tài liệu vẫn có ích |
| Gộp nhiều file PDF bị lỗi | "Odoo is unable to merge the generated PDFs" | Chỉ gặp khi in báo cáo PDF, hiện chỉ quản trị có |
| Báo không có quyền khi có từ hai công ty | "Switching company may help - in Odoo" | JSHP có một công ty |
| Khóa truy cập (passkey) trong trình quản lý mật khẩu | Tên "Odoo" | Thuộc `auth_passkey`, chưa ai dùng |
| Cài đặt, Ứng dụng, mẫu email, công ty, nhóm quyền, trang quản lý database | Tên, bản quyền, liên kết tài liệu | Chỉ quản trị thấy |
| Repo `seapro-odoo` | "Nguồn: Odoo" cạnh "SeaPro"; ghi chú vài ô của module in tem | "Nguồn" là nghĩa nghiệp vụ; phần còn lại sửa ở repo đó |
