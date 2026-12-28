# JSHP Web Branding

Thay tên và biểu tượng Odoo bằng JSHP ở màn hình, hộp báo lỗi và email mà nhân viên nhìn thấy. Tách khỏi
[`jshp_bot_branding`](../jshp_bot_branding/README.md) vì phụ thuộc `web_responsive`; database chỉ cần
đổi bot thì không phải cài module này.

## Phạm vi

| Chỗ | Odoo gốc | Sau khi cài |
| --- | --- | --- |
| Tab trình duyệt ở trang đăng nhập và home | Odoo | JSHP |
| Chân trang đăng nhập | Được hỗ trợ bởi Odoo | Bỏ |
| Menu người dùng | Hỗ trợ, Tài khoản Odoo.com của tôi | Bỏ hai mục |
| Tùy chọn của tôi → Thông báo | Trong Odoo; hộp thư đến Odoo | Trong hệ thống; hộp thư đến trong hệ thống |
| Nút giọt nước trên home, dòng Bảng lệnh | the standard odoo search tool | mở công cụ tìm kiếm có sẵn |
| Thảo luận, mục cài ứng dụng | Cài đặt Odoo | Cài đặt ứng dụng JSHP |
| Thảo luận, khi bật thông báo | Odoo sẽ gửi thông báo trên thiết bị này! | JSHP sẽ gửi thông báo trên thiết bị này! |
| Tin đầu tiên của kênh chung `general` | Welcome to Odoo! | Welcome to JSHP! |
| Thông báo của tin không có người gửi | Biểu tượng Odoo | Logo JSHP |
| Ứng dụng cài từ trình duyệt | Tên Odoo, biểu tượng vòng tím | Tên JSHP, logo JSHP |
| Trang mất mạng | Odoo sẽ tải ngay khi bạn online trở lại; logo Odoo | Hệ thống sẽ tải ngay khi bạn online trở lại; logo JSHP |
| Màn khách của Thảo luận | Tab Odoo, biểu tượng vòng tím | Tab và logo JSHP |
| Hộp báo lỗi, hộp hết phiên, hộp không có tiêu đề | Odoo Warning, Lỗi máy chủ Odoo, Odoo | JSHP thay cho Odoo |
| Quét mã vạch khi máy ảnh bị chặn, Tùy chọn của tôi khi thông báo bị chặn | Odoo cần sự cho phép của bạn trước | JSHP thay cho Odoo |
| Nhập dữ liệu từ file | Trường Odoo; Odoo có thể thử tự động phát hiện | JSHP thay cho Odoo |
| Gợi ý ở ô Trang web của liên hệ, ô địa chỉ khi chèn liên kết | vd: https://www.odoo.com | vd: https://jshp.com.vn |
| Chân email và chân trang ngoài | Được hỗ trợ bởi Odoo | Bỏ |
| Email mời dùng hệ thống, mời bật xác thực hai yếu tố | Mời kết nối với Odoo, đoạn giới thiệu Odoo | JSHP, bỏ đoạn giới thiệu |

Cài đặt, Ứng dụng và trang quản lý database chỉ quản trị thấy nên giữ nguyên. Những chỗ khác còn ghi
Odoo liệt kê ở [docs/kiem-thu/ket-qua.md](docs/kiem-thu/ket-qua.md).

## Cài đặt

`addons_path` phải có repo `web` của OCA, nơi chứa `web_responsive`.

```bash
python odoo-bin -c <config> -d <database> -i jshp_web_branding --stop-after-init
```

Database đang có `jshp_bot_branding` 1.1.x thì nâng cả hai bằng một lệnh:

```bash
python odoo-bin -c <config> -d <database> -u mail_bot -i jshp_web_branding --stop-after-init
```

Chạy xong thì khởi động lại Odoo và tải lại trình duyệt.

## Lưu ý

- Điện thoại đã cài ứng dụng tên "Odoo" phải gỡ biểu tượng cũ rồi cài lại.
- Muốn đặt tên ứng dụng khác JSHP: bật chế độ nhà phát triển, Cài đặt → Ứng dụng web lũy tiến.
- Ba ảnh trong `static/img` phóng từ logo 180×180. Có logo lớn hơn thì thay ảnh, giữ tên và kích thước.
- Sửa trang mất mạng thì tăng số ở `_get_service_worker_content`, nếu không trình duyệt đã mở Odoo vẫn
  giữ trang cũ. Database đã cài module thì nâng cấp kèm `--i18n-overwrite`, nếu không bản tiếng Việt vẫn
  là câu cũ.
- Email chỉ đổi lúc gửi đi. Mở mẫu ở Cài đặt → Mẫu email vẫn thấy chữ Odoo; sửa mẫu ở đó không mất gì.
- Chữ "Odoo" do nhân viên tự gõ trong tin nhắn, email thì giữ nguyên.
- Bảng của nút giọt nước chỉ có đủ tiếng Việt khi cài thêm `vietnamese_translations`.

## Kiểm thử

Chỉ chạy trên database test, máy phải có Chrome:

```bash
python odoo-bin -c <config> -d <db_test> -i jshp_web_branding \
  --test-enable --test-tags=/jshp_web_branding --stop-after-init \
  --max-cron-threads=0 --http-port=18549
```

Kiểm tra log có `0 failed, 0 error(s) of 28 tests` và không có chữ `skipped`. Kịch bản bấm thử và kết quả ở
[docs/kiem-thu](docs/kiem-thu/README.md).

## Changelog

### 1.0.0

- Bản đầu, thay các chỗ trong bảng trên.
