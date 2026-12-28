# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from lxml import etree

from odoo.tests.common import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestResPartner(TransactionCase):

    def test_example_of_a_website(self):
        self.env["res.lang"]._activate_lang("vi_VN")
        self.env["ir.module.module"]._get("jshp_web_branding")._update_translations(["vi_VN"])
        user = new_test_user(self.env, login="staff", groups="base.group_user")
        form = self.env.ref("base.view_partner_form")
        for lang, example in (("en_US", "e.g. https://jshp.com.vn"), ("vi_VN", "vd: https://jshp.com.vn")):
            with self.subTest(lang=lang):
                arch = self.env["res.partner"].with_user(user).with_context(lang=lang).get_view(form.id)["arch"]
                self.assertEqual(etree.fromstring(arch).xpath("//field[@name='website']/@placeholder"), [example])
                self.assertNotIn("odoo.com", arch)
