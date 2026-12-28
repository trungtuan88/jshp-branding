# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from odoo.tests.common import new_test_user, tagged

from odoo.addons.mail.tests.common import MailCommon


@tagged("post_install", "-at_install")
class TestMailMail(MailCommon):
    """Read the emails as they leave: subject, web version, text version."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["res.lang"]._activate_lang("vi_VN")
        modules = cls.env["ir.module.module"].search([
            ("name", "in", ["mail", "auth_signup", "auth_totp_mail"]), ("state", "=", "installed"),
        ])
        modules._update_translations(["vi_VN"])
        cls.users = {
            lang: new_test_user(
                cls.env, login=f"invited_{lang}", email=f"invited_{lang}@example.com", lang=lang,
                groups="base.group_user", notification_type="email",
            )
            for lang in ("en_US", "vi_VN")
        }

    def _send(self, function, *args, **kwargs):
        with self.mock_mail_gateway():
            function(*args, **kwargs)
        [email] = self._mails
        return email

    def _assert_no_odoo(self, email):
        for part in ("subject", "body", "body_alternative"):
            self.assertNotIn("Odoo", email[part])
            self.assertNotIn("odoo.com?", email[part])

    def test_standard_emails(self):
        for xmlid in (
            "auth_signup.set_password_email",
            "auth_signup.portal_set_password_email",
            "auth_signup.mail_template_user_signup_account_created",
            "auth_totp_mail.mail_template_totp_invite",
        ):
            template = self.env.ref(xmlid, raise_if_not_found=False)
            for lang, user in self.users.items():
                with self.subTest(xmlid=xmlid, lang=lang):
                    if not template:
                        self.skipTest(f"{xmlid} is not installed")
                    email = self._send(template.send_mail, user.id, force_send=True)
                    self._assert_no_odoo(email)
                    self.assertNotIn("#F1F1F1; color", email["body"], "The strip of the advertisement is empty")

    def test_invitation(self):
        template = self.env.ref("auth_signup.set_password_email", raise_if_not_found=False)
        if not template:
            self.skipTest("auth_signup is not installed")
        for lang, subject, texts, advertisements in (
            ("en_US", "invites you to connect to JSHP",
             ("Welcome to JSHP", "to connect on JSHP.", "Accept invitation", "Your sign in email is", "Enjoy JSHP!"),
             ("million", "Tour")),
            ("vi_VN", "mời bạn kết nối với JSHP",
             ("Chào mừng bạn đến với JSHP", "Chấp nhận lời mời", "Email đăng nhập của bạn", "Chúc bạn vui dùng JSHP!"),
             ("triệu", "Tour")),
        ):
            with self.subTest(lang=lang):
                user = self.users[lang]
                email = self._send(template.send_mail, user.id, force_send=True)
                self.assertTrue(email["subject"].endswith(subject), email["subject"])
                for text in (*texts, user.name, user.email):
                    self.assertIn(text, email["body"])
                for advertisement in advertisements:
                    self.assertNotIn(advertisement, email["body"])
                self.assertIn("Odoo", template.with_context(lang=lang).body_html, "The stock text is kept")

    def test_reset_password(self):
        for lang, user in self.users.items():
            with self.subTest(lang=lang):
                email = self._send(user.with_context(create_user=False).action_reset_password)
                self._assert_no_odoo(email)
                self.assertIn(user.company_id.name, email["body"])

    def test_notification(self):
        """The advertisement goes, the link to stop following stays."""
        for lang, unfollow in (("en_US", "Unfollow"), ("vi_VN", "Ngừng theo dõi")):
            for layout in ("mail.mail_notification_layout", "mail.mail_notification_light"):
                with self.subTest(lang=lang, layout=layout):
                    user = self.users[lang]
                    record = self.env["res.partner"].create({"name": "Steel coil"}).with_user(self.user_admin)
                    record.message_subscribe(user.partner_id.ids)
                    email = self._send(
                        record.with_context(email_notification_allow_footer=True).message_post,
                        body="Coil received", message_type="comment", subtype_xmlid="mail.mt_comment",
                        email_layout_xmlid=layout,
                    )
                    self._assert_no_odoo(email)
                    self.assertIn("Coil received", email["body"])
                    if layout == "mail.mail_notification_layout":
                        self.assertRegex(email["body"], rf'id="mail_unfollow">\s*<a [^>]*>{unfollow}</a>')

    def test_text_of_the_staff_is_untouched(self):
        body = (
            '<p>Powered by <a href="https://www.odoo.com">Odoo</a>, see '
            '<a href="https://www.odoo.com/documentation?utm_source=db">Odoo help</a></p>'
        )
        email = self._send(self.env["mail.mail"].create({
            "subject": "Odoo is down on Sunday", "body_html": body, "email_to": "staff@example.com",
        }).send)
        self.assertEqual(email["subject"], "Odoo is down on Sunday")
        self.assertEqual(email["body"], body)
