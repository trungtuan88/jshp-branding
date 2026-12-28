# Kịch bản bấm thử `jshp_bot_branding`

Cần ba database thử, lên bản mới đúng đường của production (cài bản cũ, `-u mail_bot`, rồi `-u web_responsive`):

| Database | Dùng cho |
| --- | --- |
| Máy | Nhóm T, B, F01 |
| Gỡ | Nhóm G |
| Web | F02, F03 (cài thêm app Website) |

Ba tài khoản: quản trị (tiếng Việt), nhân viên (tiếng Việt), nhân viên (tiếng Anh). **Home** là màn hình ứng dụng của `web_responsive`. **Khách** là cửa sổ ẩn danh.

## T. Thông số hệ thống và nhãn

Quản trị, database Máy.

| Ca | Thao tác | Mong đợi |
| --- | --- | --- |
| T01 | Bật chế độ nhà phát triển → Cài đặt → Kỹ thuật → Thông số hệ thống, tìm `jshp_bot_branding`, rồi bỏ lọc | Không có dòng nào của module, không có dòng cao bất thường |
| T02 | Mở hồ sơ nhân viên → tab Tùy chọn, ở chế độ thường rồi ở chế độ nhà phát triển | Chế độ thường không có ô này; chế độ nhà phát triển có "Trạng thái JSHPBot" |
| T03 | Đổi ngôn ngữ của quản trị sang tiếng Anh, mở lại hồ sơ đó, rồi trả về tiếng Việt | "JSHPBot Status", rồi lại "Trạng thái JSHPBot" |

## B. Bot

Database Máy. B02–B08 làm lần lượt, mỗi ca hai lượt: nhân viên tiếng Việt và nhân viên tiếng Anh. Không câu nào của bot được nhắc Odoo.

| Ca | Thao tác | Mong đợi |
| --- | --- | --- |
| B01 | Thảo luận → JSHPBot, bấm ảnh cạnh một tin của bot | Tên JSHPBot và logo JSHP ở danh sách, tiêu đề, tin nhắn, thẻ; thẻ ghi `jshpbot@example.com` |
| B02 | Quản trị đặt trạng thái bot của nhân viên về "Not initialized", nhân viên tải lại `/odoo` | Có lời chào mới "Ứng dụng trò chuyện này giúp nhân viên cộng tác hiệu quả", mời gửi biểu tượng cảm xúc |
| B03 | Gửi 👍 | Bot hướng dẫn gõ `/` |
| B04 | Gõ `/`, chọn help, gửi | Bot hướng dẫn gọi `@JSHPBot`, không thấy thẻ HTML |
| B05 | Gửi một câu thường, rồi gõ `@JSHP`, chọn bot, gửi | Câu nhắc cũng ghi `@JSHPBot`; gọi xong bot trả lời và mời gửi tệp |
| B06 | Gửi một ảnh | Bot hướng dẫn gõ `::` |
| B07 | Gõ `::`, chọn câu soạn sẵn, gửi | Hai tin kết thúc, có lời mời xem lại và "Chúc bạn khám phá JSHP vui vẻ!" |
| B08 | Gõ đúng câu bot mời để xem lại, đi hết một vòng nữa, rồi gửi `?` | Hướng dẫn chạy lại từ đầu và kết thúc như B07. Trả lời `?` chỉ sang quản trị viên, không có liên kết |
| B09 | Tạo kênh nội bộ, thêm bot ở Kênh → Thành viên, tải lại, gõ `@JSHP` rồi gửi. Lưu trữ kênh | Gợi ý và tin đã gửi hiện JSHPBot |
| B10 | Điện thoại Android: mở JSHPBot, chạm ảnh bot, gửi một tin, xoay ngang rồi xoay dọc | Tên JSHPBot, logo JSHP; bot trả lời; bàn phím không che ô soạn |

## F. Favicon

Xem thẻ `shortcut icon` trong Elements rồi mở ảnh đó.

| Ca | Thao tác | Mong đợi |
| --- | --- | --- |
| F01 | Database Máy: trang đăng nhập, home, Thảo luận | Cả ba dùng logo JSHP |
| F02 | Database Web: Cài đặt Website → đổi favicon, mở trang chủ bằng khách | Trang chủ dùng favicon vừa đặt; home của database Máy vẫn là logo JSHP |
| F03 | Xóa favicon của Website, xem lại bằng khách, rồi đặt lại ảnh cũ | Website tự cấp ảnh giữ chỗ, **không** về logo JSHP. Đây là cách làm của Odoo |

## G. Gỡ rồi cài lại

Database Gỡ. Quản trị gỡ và cài ở Ứng dụng (bỏ lọc "Ứng dụng"), nhân viên xem cùng một cuộc trò chuyện với bot trước và sau. Tải lại trang sau mỗi lần. Gỡ module này thì `jshp_web_branding` cũng gỡ theo.

| Ca | Thao tác | Mong đợi |
| --- | --- | --- |
| G01 | Gỡ | Bot thành OdooBot với hình robot gốc, email `odoobot@example.com`; favicon về biểu tượng Odoo; Thảo luận vẫn mở được |
| G02 | Cài lại | JSHPBot, logo JSHP, favicon JSHP |
| G03 | Người dùng → lọc người dùng không hoạt động → bot: đổi tên và ảnh, rồi gỡ | Tên và ảnh tự đặt còn nguyên |
| G04 | Cài lại | JSHPBot, logo JSHP |
