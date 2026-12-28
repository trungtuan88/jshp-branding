# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

import io

from lxml import html
from PIL import Image

from odoo.tests.common import HttpCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestWebManifest(HttpCase):

    def _manifest(self):
        return self.url_open("/web/manifest.webmanifest").json()

    def test_installed_app(self):
        manifest = self._manifest()
        self.assertEqual(manifest["name"], "JSHP")
        self.assertEqual([icon["sizes"] for icon in manifest["icons"]], ["192x192", "512x512"])
        for icon in manifest["icons"]:
            image = Image.open(io.BytesIO(self.url_open(icon["src"]).content))
            self.assertEqual("%dx%d" % image.size, icon["sizes"])

    def test_name_chosen_in_the_settings(self):
        self.env["ir.config_parameter"].set_param("web.web_app_name", "Warehouse")
        self.assertEqual(self._manifest()["name"], "Warehouse")

    def test_offline_page(self):
        for lang in ("en_US", "vi_VN"):
            self.env["res.lang"]._activate_lang(lang)
        self.env["ir.module.module"]._get("jshp_web_branding")._update_translations(["vi_VN"])
        for lang, text in (
            ("en_US", "The system will load as soon as you're back online."),
            ("vi_VN", "Hệ thống sẽ tải ngay khi bạn online trở lại."),
        ):
            with self.subTest(lang=lang):
                user = new_test_user(self.env, login=f"offline_{lang}", groups="base.group_user", lang=lang)
                self.authenticate(user.login, user.login)
                [card] = html.fromstring(self.url_open("/odoo/offline").text).find_class("card")
                self.assertIn(text, card.text_content())
                self.assertNotIn("Odoo", card.text_content())
                self.assertIn("JSHP", card.find("img").get("alt"))

    def test_offline_page_is_renewed(self):
        """Browsers download the offline page again only when this script differs from the one they know."""
        self.assertIn("\n// JSHP offline page", self.url_open("/web/service-worker.js").text)
