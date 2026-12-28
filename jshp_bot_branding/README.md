# JSHP Bot Branding

Addon Odoo 19 đổi tên bot hệ thống thành **JSHPBot**, phụ thuộc `mail_bot`.

## Phạm vi

- Đổi tên contact `base.partner_root`; tài khoản `base.user_root`, tác giả
  trong chatter, Discuss và danh sách gợi ý @mention dùng cùng contact này.
- Đổi email mặc định `odoobot@example.com` thành `jshpbot@example.com`. Email
  tự đặt thì giữ nguyên.
- Lời chào và mọi câu trả lời của bot không nhắc Odoo, gọi bot là `@JSHPBot`.
  Gửi `?` thì bot chỉ sang quản trị viên thay cho hai liên kết tới odoo.com.
  Các bước hướng dẫn giữ như Odoo gốc.
- Đổi nhãn trạng thái thành `JSHPBot Status`, có bản dịch tiếng Việt.
- Áp lại tên và ảnh khi nâng cấp addon, kể cả khi contact gốc có `noupdate`.
- Khi gỡ addon, trả tên và email về giá trị gốc của Odoo nếu chúng vẫn là giá
  trị addon đã đặt. Tên tùy chỉnh có trước lúc cài sẽ không được lưu lại.
- Trang đăng nhập dùng logo công ty theo cơ chế chuẩn Odoo (`/web/binary/company_logo`).
  Đổi logo trong cấu hình công ty sẽ cập nhật các vị trí dùng logo công ty,
  bao gồm báo cáo/hóa đơn theo cấu hình chuẩn.
- Favicon và ảnh JSHPBot dùng file logo mặc định trong module, độc lập với
  logo công ty. Trang có biểu tượng riêng thì giữ biểu tượng đó: nếu cài app
  Website thì đặt favicon trong cài đặt Website.
- Khi gỡ addon, trả ảnh bot về ảnh gốc của Odoo nếu ảnh hiện tại vẫn là logo
  JSHP. Ảnh tự đặt thì giữ nguyên.

Không sửa mã nguồn Odoo, ID, login hoặc quyền truy cập.
Không thay nội dung tin nhắn đã lưu, tên addon chuẩn trong Apps, nội dung
mẹo email của `digest`. Tên tác giả của tin nhắn cũ vẫn đổi theo contact hệ
thống. Tab, trang đăng nhập, menu người dùng và ứng dụng cài lên điện thoại do
[`jshp_web_branding`](../jshp_web_branding/README.md) lo.

## Cài đặt / nâng cấp

Thêm thư mục `jshp-branding` vào `addons_path` trong cấu hình, khởi động lại
Odoo và cập nhật danh sách Apps. Bỏ bộ lọc Apps rồi tìm **JSHP Bot Branding**.
Hoặc dùng Python environment đang chạy Odoo:

```bash
python odoo-bin -c <config> -d <database> -i jshp_bot_branding --stop-after-init
# Nâng cấp:
python odoo-bin -c <config> -d <database> -u jshp_bot_branding --stop-after-init
```

Tải lại trình duyệt sau khi cài. Module không tự cài vào database đang chạy.

**Lên từ 1.1.x thì chạy `-u mail_bot`** thay cho `-u jshp_bot_branding`. Bản 1.1.x
ghi đè nhãn của trường trong `mail_bot`; lệnh này nạp lại nhãn gốc rồi nâng luôn
module này.

## Kiểm thử

Chỉ chạy trên database test:

```bash
python odoo-bin -c <config> -d <db_test> -i jshp_bot_branding \
  --test-enable --test-tags=/jshp_bot_branding --stop-after-init \
  --max-cron-threads=0 --http-port=18549
```

Kiểm tra log có `0 failed, 0 error(s) of 11 tests`. Kịch bản bấm thử và kết quả ở
[docs/kiem-thu](docs/kiem-thu/README.md).

## Changelog

### 1.2.0

- Không lưu ảnh bot vào Thông số hệ thống nữa; nâng cấp sẽ xóa hai thông số cũ.
- Favicon giữ biểu tượng riêng của trang nếu có.
- Nhãn `JSHPBot Status` đặt ở form người dùng, không mất tiếng Việt khi nâng cấp
  module khác.
- Lời chào, câu kết và câu trả lời `?` của bot không còn nhắc Odoo.
- Email mặc định của bot thành `jshpbot@example.com`.
- Đủ hai file dịch `.pot` và `vi_VN.po`.

### 1.1.1

- Bỏ logo cố định trên trang đăng nhập; dùng lại logo công ty của Odoo.
- Favicon và ảnh JSHPBot tiếp tục dùng logo mặc định của module.
- Trước đăng nhập, Odoo chọn logo theo database/công ty mặc định; chưa có
  ngữ cảnh công ty đang chọn của người dùng.

### 1.1.0

- Thêm logo JSHP trên trang đăng nhập, favicon và ảnh bot.
- Giữ file PNG gốc 180×180 nền trong suốt.
- Kế thừa `web.login_layout` và `web.layout`; không đổi logo công ty trên
  hóa đơn/báo cáo, logo website riêng hoặc trang quản lý database.
- Khi nâng cấp, tên và ảnh bot được áp lại. Sau khi cập nhật, khởi động lại
  Odoo và tải lại trình duyệt; favicon có thể cần xóa cache.

### 1.0.0

- Đổi tên bot, nhãn trạng thái và hướng dẫn @mention sang JSHPBot.
