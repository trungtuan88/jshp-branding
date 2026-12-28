# Kiểm thử `jshp_web_branding`

| File | Nội dung |
| --- | --- |
| `kich-ban-giao-dien.md` | 34 ca bấm thử: màn hình, hộp báo lỗi, email, Android, iPhone |
| `ket-qua.md` | Lịch sử các lượt test, chỗ còn hiện "Odoo" |

```bash
python odoo-bin -c /path/to/test.conf -d TEST_DATABASE -i jshp_web_branding \
  --test-enable --test-tags=/jshp_web_branding --without-demo=True --stop-after-init \
  --max-cron-threads=0 --http-port=18549
```

| File test | Kiểm gì |
| --- | --- |
| `test_webclient` | Tab, chân trang, biểu tượng iPhone, màn khách. Sáu test chạy trên Chrome thật: tab và menu, tab của khách, kênh chung, hộp không tiêu đề, hộp lỗi máy chủ, biểu tượng thông báo |
| `test_webmanifest` | Tên và biểu tượng khi cài ứng dụng, tên tự đặt, trang mất mạng |
| `test_ir_http` | Các câu trong `WEBCLIENT_TERMS`, `REWORDED_TERMS` ở tiếng Anh và tiếng Việt, câu khác giữ nguyên |
| `test_mail_mail` | Email lúc rời máy chủ, hai thứ tiếng: thư mời, đặt lại mật khẩu, thông báo; thư nhân viên tự viết giữ nguyên |
| `test_mail_thread` | Biểu tượng của thông báo đẩy |
| `test_res_partner` | Gợi ý ở ô Trang web của liên hệ |
| `test_res_users` | "Trong hệ thống", chú thích, bảng của nút giọt nước |

## Khi nào phải test lại

- Nâng cấp Odoo hoặc `web_responsive`: test tự động, rồi H01–H05, H11, L01–L05, L10, E01–E03, P02.
- Đổi ảnh trong `static/img` hoặc `controllers/webmanifest.py`: test tự động, H06, H07, H10, P04–P06.
- Đổi `static/src`: test tự động, H02, H04, H08, L01, L02, L04, L11.
- Đổi `models/mail_mail.py` hoặc `models/mail_template.py`: test tự động, nhóm E.
- Cài thêm app có gửi email riêng (Chi phí, Khảo sát, Website…): mở một email của app đó xem còn "Odoo" không.

## Lưu ý

- `test_terms_still_exist` hỏng nghĩa là Odoo đã đổi câu gốc: sửa `WEBCLIENT_TERMS` hoặc `REWORDED_TERMS` trong `models/ir_http.py` theo câu mới.
- Máy không có Chrome thì sáu test bị bỏ qua mà tổng vẫn ghi đủ 28. Log phải không có chữ `skipped`.
- Chrome trên điện thoại phải từ bản 117, cũ hơn thì Odoo 19 báo "Rất tiếc!" khi mở khung chat.
- Trang thử không có HTTPS thì điện thoại chỉ cài được khi mở qua `localhost` (`adb reverse`).
