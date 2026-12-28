# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

import base64

from odoo.tests.common import TransactionCase, new_test_user
from odoo.tools import file_open

from odoo.addons.jshp_bot_branding.hooks import uninstall_hook


def read_image(path):
    with file_open(path, "rb") as image:
        return base64.b64encode(image.read())


class TestBotBranding(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.bot = cls.env.ref("base.partner_root")
        cls.logo = read_image("jshp_bot_branding/static/img/jshp_logo.png")
        cls.stock_avatar = read_image("mail/static/src/img/odoobot.png")
        cls.employee = new_test_user(
            cls.env, login="bot_branding_employee", groups="base.group_user", lang="en_US",
        )

    def _chat_as_employee(self, state):
        self.employee.odoobot_state = state
        return self.env["discuss.channel"].with_user(self.employee)._get_or_create_chat(
            [self.bot.id, self.employee.partner_id.id]
        )

    def _last_bot_bodies(self, channel, count=1):
        messages = channel.sudo().message_ids.filtered(lambda m: m.author_id == self.bot)
        return " ".join(messages[:count].mapped("body"))

    def test_identity(self):
        self.assertEqual(self.bot.name, "JSHPBot")
        self.assertEqual(self.bot.email, "jshpbot@example.com")
        self.assertEqual(self.env.ref("base.user_root").name, "JSHPBot")
        self.assertEqual(self.bot.image_1920, self.logo)

    def test_upgrade_keeps_custom_email(self):
        self.bot.write({"name": "OdooBot", "email": "it@jshp.example"})
        self.env["res.users"]._apply_jshp_bot_identity()
        self.assertEqual(self.bot.name, "JSHPBot")
        self.assertEqual(self.bot.email, "it@jshp.example")

    def test_greeting(self):
        self.env["res.lang"]._activate_lang("vi_VN")
        for lang, text in (
            ("en_US", "This chat helps employees collaborate efficiently."),
            ("vi_VN", "Ứng dụng trò chuyện này giúp nhân viên cộng tác hiệu quả."),
        ):
            with self.subTest(lang=lang):
                user = new_test_user(self.env, login=f"greeted_{lang}", groups="base.group_user", lang=lang)
                user.with_user(user).with_context(lang=lang)._on_webclient_bootstrap()
                self.assertEqual(user.odoobot_state, "onboarding_emoji")
                channel = self.env["discuss.channel"].with_user(user)._get_or_create_chat(
                    [self.bot.id, user.partner_id.id]
                )
                greeting = self._last_bot_bodies(channel)
                self.assertIn(text, greeting)
                self.assertIn('<span class="o_odoobot_command">:)</span>', greeting)
                self.assertNotIn("Odoo", greeting)

    def test_answers_mention_new_name(self):
        channel = self._chat_as_employee("onboarding_command")
        channel.execute_command_help()
        channel.message_post(body="hello", message_type="comment")
        answers = self._last_bot_bodies(channel, 2)
        self.assertEqual(answers.count("@JSHPBot</span>"), 2)
        self.assertNotIn("OdooBot", answers)

    def test_mention_moves_the_tour_on(self):
        channel = self._chat_as_employee("onboarding_ping")
        channel.message_post(body="@JSHPBot", message_type="comment", partner_ids=self.bot.ids)
        self.assertEqual(self.employee.odoobot_state, "onboarding_attachement")
        self.assertIn("sending an attachment", self._last_bot_bodies(channel))

    def test_list_answer(self):
        channel = self._chat_as_employee("onboarding_canned")
        channel.with_context(canned_response_ids=[1]).message_post(body="Thanks", message_type="comment")
        self.assertEqual(self.employee.odoobot_state, "idle")
        closing = self._last_bot_bodies(channel)
        self.assertIn("start the tour", closing)
        self.assertIn("Enjoy exploring JSHP!", closing)

    def test_help_does_not_leave_for_odoo(self):
        self.env["res.lang"]._activate_lang("vi_VN")
        for lang, text in (("en_US", "contact your administrator"), ("vi_VN", "liên hệ quản trị viên")):
            with self.subTest(lang=lang):
                channel = self._chat_as_employee("idle").with_context(lang=lang)
                channel.message_post(body="?", message_type="comment")
                answer = self._last_bot_bodies(channel)
                self.assertIn(text, answer)
                self.assertNotIn("odoo.com", answer)

    def test_status_label(self):
        self.env["res.lang"]._activate_lang("vi_VN")
        self.env["ir.module.module"].search([("name", "=", "jshp_bot_branding")])._update_translations(["vi_VN"])
        for lang, label in (("en_US", "JSHPBot Status"), ("vi_VN", "Trạng thái JSHPBot")):
            view = self.env.ref("base.view_users_form").with_context(lang=lang)
            self.assertIn(f'string="{label}"', view.get_combined_arch())

    def test_favicon_keeps_page_icon(self):
        for x_icon, expected in ((False, "/jshp_bot_branding/static/img/jshp_logo.png"), ("/own.ico", "/own.ico")):
            layout = self.env.ref("web.layout")._get_combined_arch()
            icon = layout.xpath("//link[@rel='shortcut icon']")[0]
            self.assertEqual(eval(icon.get("t-att-href"), {"x_icon": x_icon}), expected)  # noqa: S307

    def test_uninstall_restores_stock_identity(self):
        uninstall_hook(self.env)
        self.assertEqual(self.bot.name, "OdooBot")
        self.assertEqual(self.bot.email, "odoobot@example.com")
        self.assertEqual(self.bot.image_1920, self.stock_avatar)

    def test_uninstall_keeps_custom_identity(self):
        custom = read_image("base/static/img/avatar_grey.png")
        self.bot.email = "it@jshp.example"
        for name, avatar, expected_name, expected_avatar in (
            ("Custom", self.logo, "Custom", self.stock_avatar),
            ("JSHPBot", custom, "OdooBot", custom),
        ):
            with self.subTest(name=name):
                self.bot.write({"name": name, "image_1920": avatar})
                uninstall_hook(self.env)
                self.assertEqual(self.bot.name, expected_name)
                self.assertEqual(self.bot.image_1920, expected_avatar)
                self.assertEqual(self.bot.email, "it@jshp.example")
