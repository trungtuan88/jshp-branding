# Kết quả kiểm thử

| Ngày | Lý do | Nơi chạy | Kết quả |
| --- | --- | --- | --- |
| 28/12/2026 | Viết 1.2.0 | Codex bấm thử nhóm T, B, F, G trên Chrome máy tính, ba database thử | 19/19 đạt. F03 đạt sau khi sửa kịch bản mong đợi sai |
| 28/12/2026 | B10 trên điện thoại | Android 13 ảo, Chrome 109 | Không làm được, Chrome quá cũ so với Odoo 19 |
| 28/12/2026 | Làm lại B10 | Android 17 ảo, Chrome 145 | Đạt |
| 28/12/2026 | Thêm lời chào, câu kết, câu trả lời `?`, email của bot | Database mới và bản nâng từ 1.1.1 | 11/11 test tự động ở cả hai |
| 28/12/2026 | Như trên | Chrome 159 máy tính, tiếng Việt và tiếng Anh | B01–B08 đạt |
| 28/12/2026 | Như trên | Gỡ trên bản nâng từ 1.1.1 | Tên, email về như Odoo gốc |

Sau lần thêm lời chào không bấm lại T, F, G, B09, B10, vì phần đó không đổi. B08 bấm lại bốn bước đầu của vòng xem lại.

Chưa thử: iPhone, Firefox, cài cùng `web_favicon`.

## Có sẵn trong Odoo, không sửa ở đây

- Chrome dưới bản 117 báo "Rất tiếc!" khi mở khung chat, vì `mail` dùng `Object.groupBy`. Đã gặp trên Chrome 109. iPhone dưới iOS 17.4 cũng thiếu hàm này, chưa thử.
- Câu "Great! You can customize canned responses in the Discuss app." chưa có bản dịch tiếng Việt.
- `/help` tiếng Việt ghi `:shortcut`, đúng ra là `::shortcut`.
- Màn 844×390: đầu phần giới thiệu JSHPBot bị cắt ở mép trên khung chat.
- Lời chào cũ có chữ Odoo vẫn nằm trong lịch sử trò chuyện, vì module không sửa tin đã gửi.
