# Kiểm thử `jshp_bot_branding`

| File | Nội dung |
| --- | --- |
| `kich-ban-giao-dien.md` | 20 ca bấm thử |
| `ket-qua.md` | Lịch sử các lượt test |

Tab, trang đăng nhập, menu người dùng và ứng dụng cài lên điện thoại thử theo tài liệu của `jshp_web_branding`.

```bash
python odoo-bin -c /path/to/test.conf -d TEST_DATABASE -i jshp_bot_branding \
  --test-enable --test-tags=/jshp_bot_branding --without-demo=True --stop-after-init \
  --max-cron-threads=0 --http-port=18549
```

| Test | Kiểm gì |
| --- | --- |
| `test_identity` | Tên, email và ảnh bot là của JSHP |
| `test_upgrade_keeps_custom_email` | Nâng cấp giữ email người dùng tự đặt |
| `test_greeting` | Lời chào không nhắc Odoo, ở tiếng Anh và tiếng Việt |
| `test_answers_mention_new_name` | Mọi câu bot nhắc tên mình đều là `@JSHPBot` |
| `test_mention_moves_the_tour_on` | Gọi `@JSHPBot` thì bot trả lời và sang bước sau |
| `test_list_answer` | Câu trả lời gồm hai tin không làm bot dừng, câu kết nhắc JSHP |
| `test_help_does_not_leave_for_odoo` | Trả lời `?` không có liên kết tới odoo.com |
| `test_status_label` | Nhãn trạng thái đúng ở tiếng Anh và tiếng Việt |
| `test_favicon_keeps_page_icon` | Trang có biểu tượng riêng thì giữ, không có thì dùng logo JSHP |
| `test_uninstall_restores_stock_identity` | Gỡ thì trả tên, email và ảnh gốc của Odoo |
| `test_uninstall_keeps_custom_identity` | Gỡ thì giữ tên, email hoặc ảnh do người dùng tự đặt |

## Khi nào phải test lại

- Nâng cấp Odoo hoặc sửa `models/`: test tự động, nhóm B và T.
- Đổi logo hoặc `views/branding_templates.xml`: test tự động, nhóm F.
- Đổi `hooks.py`, `data/`, `migrations/`: test tự động, T01 trên bản sao đã nâng cấp, nhóm G.

## Lưu ý

- Từ 1.1.x phải nâng cấp bằng `-u mail_bot`. Chỉ `-u jshp_bot_branding` thì tên trường trong `mail_bot` vẫn giữ nhãn cũ.
- Module viết lại hàm gửi lời chào `_init_odoobot` của `mail_bot`. Nâng cấp Odoo thì so lại hàm gốc.
- Test tự động không bắt được: quên khai báo `uninstall_hook` trong manifest (ca G01), favicon bị trình duyệt nhớ bản cũ (nhóm F).
- App Website luôn tự cấp favicon riêng, kể cả khi ô favicon để trống. Logo JSHP không bao giờ hiện trên trang của Website.
- B10 cần Chrome từ bản 117; cũ hơn thì Odoo 19 báo "Rất tiếc!" khi mở khung chat. Máy ảo Android 17 có Chrome 145 làm được, nhưng cần khoảng 5,5 GB RAM.
- Đừng cắt mạng điện thoại bằng chế độ máy bay: Odoo ngừng nhận tin đẩy, bot trả lời mà màn hình không hiện.
