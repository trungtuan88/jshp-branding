# Kịch bản bấm thử `jshp_web_branding`

Database thử có `jshp_web_branding`, `vietnamese_translations`, một kênh Thảo luận không giới hạn nhóm. Hai tài khoản nhân viên, tiếng Việt và tiếng Anh, bật "Mở màn hình ứng dụng khi đăng nhập". **Khách** là cửa sổ ẩn danh.

Mỗi ca chỉ đạt khi chỗ đang xem không còn chữ, hình hay liên kết nào của Odoo, kể cả tab và favicon.

## H. Máy tính

Làm ở cả hai ngôn ngữ.

| Ca | Ai | Thao tác | Mong đợi |
| --- | --- | --- | --- |
| H01 | Khách | Mở `/web/login`, rồi Đặt lại mật khẩu | Tab "JSHP", không có chân trang, không có dòng kẻ trống |
| H02 | Nhân viên | Đăng nhập, xem home | Tab "JSHP" |
| H03 | Nhân viên | Nút giọt nước → mở hộp tùy chọn | Ba dòng giải thích không nhắc Odoo |
| H04 | Nhân viên | Mở menu người dùng | Chỉ còn Phím tắt, trạng thái, Tùy chọn của tôi, Cài đặt ứng dụng, Đăng xuất |
| H05 | Nhân viên | Tùy chọn của tôi, rê chuột lên dấu ? cạnh Thông báo | "Trong hệ thống"; chú thích ghi "hộp thư đến trong hệ thống" |
| H06 | Nhân viên | Mở `/odoo/offline` | Logo JSHP, "Hệ thống sẽ tải ngay khi bạn online trở lại" |
| H07 | Nhân viên | Mở home, ngắt mạng, bấm một app. Đóng hẳn trình duyệt, mở lại `/odoo` | Báo "Kết nối bị mất"; mở lại thì hiện trang ở H06 |
| H08 | Khách | Mở liên kết mời vào kênh | Tab "JSHP", favicon JSHP |
| H09 | Nhân viên | Đăng xuất | Tab "JSHP" |
| H10 | Nhân viên | Dùng trình duyệt đã mở Odoo **trước khi cài module**: mở lại home một lần, rồi làm H07 | Trang mất mạng là của JSHP, không phải bản cũ |
| H11 | Nhân viên | Chrome chưa cài ứng dụng: ở home, mở biểu tượng tin nhắn | Dòng đầu là "Cài đặt ứng dụng JSHP"; bấm Cài đặt thì Chrome hỏi cài |

## L. Hộp báo lỗi, quyền truy cập, nhập dữ liệu

Làm ở cả hai ngôn ngữ. Ca ghi "lệnh A" thì mở home, bấm F12 → Console, dán lệnh ở cuối mục này.

| Ca | Ai | Thao tác | Mong đợi |
| --- | --- | --- | --- |
| L01 | Nhân viên | Thảo luận → kênh `general`, kéo lên tin đầu tiên | Tin chào của JSHPBot, dòng tiêu đề ghi "Welcome to JSHP!" |
| L02 | Nhân viên | Lệnh A, bấm "Xem thông tin kỹ thuật" | Hộp "Rất tiếc!"; phần kỹ thuật ghi "Lỗi máy chủ JSHP" và "JSHP Server Error" |
| L03 | Nhân viên | Lệnh B | Tiêu đề "Cảnh báo hệ thống", tiếng Anh "JSHP Warning" |
| L04 | Nhân viên | Lệnh C | Hộp hồ sơ người dùng, tiêu đề "JSHP" |
| L05 | Nhân viên | Mở home ở hai tab, đăng xuất ở tab một, bấm một app ở tab hai | "Phiên làm việc đã hết hạn", tiếng Anh "JSHP Session Expired" |
| L06 | Nhân viên | Chặn máy ảnh cho trang ở biểu tượng cạnh ô địa chỉ, rồi lệnh D | "JSHP cần sự cho phép của bạn trước." |
| L07 | Nhân viên | Chặn thông báo cho trang, mở Tùy chọn của tôi | "Thông báo đẩy JSHP đã bị chặn." |
| L08 | Nhân viên | Tùy chọn của tôi → Chữ ký, gõ `/link`, Enter | Ô địa chỉ gợi ý "vd: https://jshp.com.vn" |
| L09 | Người được tạo bản ghi | Danh sách bất kỳ → bánh răng → Nhập bản ghi, tải lên một file CSV, bỏ chọn "Dùng hàng đầu làm phần header" | "Trường JSHP"; "JSHP có thể thử tự động phát hiện"; dấu ? cạnh Định dạng Ngày không nhắc Odoo |
| L10 | Người được tạo liên hệ | Tạo liên hệ mới | Ô Trang web gợi ý "vd: https://jshp.com.vn" |
| L11 | Nhân viên và quản trị | Nhân viên cho phép thông báo rồi chuyển sang cửa sổ khác; quản trị chạy lệnh E trong `odoo-bin shell` | Thông báo có logo JSHP |

```js
// A
odoo.__WOWL_DEBUG__.root.env.services.orm.call("res.users", "has_group", [])
// B
odoo.__WOWL_DEBUG__.root.env.services.dialog.add(odoo.loader.modules.get("@web/core/errors/error_dialogs").WarningDialog, { message: "thử" })
// C
odoo.__WOWL_DEBUG__.root.env.services.action.doAction({ type: "ir.actions.act_window", res_model: "res.users", res_id: 2, views: [[false, "form"]], target: "new" })
// D
odoo.loader.modules.get("@web/core/barcode/barcode_dialog").scanBarcode(odoo.__WOWL_DEBUG__.root.env)
```

```python
# E
env.ref("mail.channel_all_employees").message_post(body="thử", author_id=False, email_from="may@example.com", message_type="comment", subtype_xmlid="mail.mt_comment"); env.cr.commit()
```

## E. Email

Database thử có máy chủ thư và `auth_totp_mail`. Người nhận lần lượt dùng tiếng Việt, tiếng Anh. Không thư nào được còn chữ Odoo hay dòng "Được hỗ trợ bởi".

| Ca | Ai | Thao tác | Mong đợi |
| --- | --- | --- | --- |
| E01 | Quản trị | Tạo người dùng mới có email | "… mời bạn kết nối với JSHP"; không có đoạn giới thiệu số người dùng Odoo; nút Chấp nhận lời mời mở được |
| E02 | Khách | Trang đăng nhập → Đặt lại mật khẩu | Thư có nút Thay đổi mật khẩu |
| E03 | Quản trị | Nhắc tên trong chatter một nhân viên nhận thông báo qua email | Thư có nút Xem, tên bản ghi, nội dung |
| E04 | Nhân viên | Đổi mật khẩu | "Cập nhật bảo mật: Mật khẩu đã thay đổi" |
| E05 | Quản trị | Mở một người dùng → bánh răng → Mời sử dụng xác thực hai yếu tố | Tiêu đề "… trên tài khoản JSHP của bạn" |

## P. Điện thoại Android

| Ca | Thao tác | Mong đợi |
| --- | --- | --- |
| P01 | Đăng nhập, xem home, menu người dùng, nút giọt nước | Như H01–H04, không phải cuộn ngang |
| P02 | Mở biểu tượng tin nhắn | Dòng đầu là "Cài đặt ứng dụng JSHP" |
| P03 | Chạm Bật thông báo → Cho phép | "JSHP sẽ gửi thông báo trên thiết bị này!" |
| P04 | Chạm Cài đặt ứng dụng JSHP, thêm vào màn hình chính | Hộp cài đặt và màn hình chính ghi "JSHP", logo JSHP |
| P05 | Mở từ biểu tượng, rồi xem Ứng dụng gần đây | Màn chờ nền trắng, logo và tên JSHP; vào thẳng home; thẻ có logo JSHP |
| P06 | Ngắt mạng, mở lại từ biểu tượng, nối mạng, chạm Kiểm tra lại | Trang mất mạng của JSHP, rồi về home |

## I. iPhone

| Ca | Thao tác | Mong đợi |
| --- | --- | --- |
| I01 | Safari → Chia sẻ → Thêm vào MH chính, mở từ biểu tượng | Tên JSHP, logo JSHP |
