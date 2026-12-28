# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from odoo.tests.common import TransactionCase


class TestResUsers(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["res.lang"]._activate_lang("vi_VN")
        cls.env["ir.module.module"]._get("jshp_web_branding")._update_translations(["vi_VN"])

    def test_notification_preference(self):
        for lang, label, inbox in (
            ("en_US", "In the system", "your inbox in the system"),
            ("vi_VN", "Trong hệ thống", "hộp thư đến trong hệ thống"),
        ):
            with self.subTest(lang=lang):
                field = self.env["res.users"].with_context(lang=lang).fields_get(["notification_type"])["notification_type"]
                self.assertEqual(dict(field["selection"])["inbox"], label)
                self.assertIn(f"- {label}: ", field["help"])
                self.assertIn(inbox, field["help"])
                self.assertNotIn("Odoo", field["help"])

    def test_fields_get_without_the_labels(self):
        fields = self.env["res.users"].fields_get(["name", "notification_type"], ["type"])
        self.assertEqual(fields, {"name": {"type": "char"}, "notification_type": {"type": "selection"}})

    def test_search_type_help(self):
        form = self.env.ref("web_responsive.res_users_view_form_apps_menu_preferences")
        for lang, text in (("en_US", "the standard search tool"), ("vi_VN", "mở công cụ tìm kiếm có sẵn")):
            with self.subTest(lang=lang):
                cells = form.with_context(lang=lang)._get_combined_arch().xpath("//table/tr/td")
                self.assertEqual(len(cells), 3)
                self.assertEqual(cells[2].text, text)
