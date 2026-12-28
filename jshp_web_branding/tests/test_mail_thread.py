# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from odoo.tests.common import TransactionCase
from odoo.tools import file_path


class TestMailThread(TransactionCase):

    def test_icon_of_a_push_notification(self):
        partner = self.env["res.partner"].create({"name": "Steel coil"})
        author = self.env.user.partner_id
        for author_id, icon in (
            (False, "/jshp_web_branding/static/img/icon_192.png"),
            (author.id, f"/web/image/res.partner/{author.id}/avatar_128"),
        ):
            with self.subTest(author_id=author_id):
                message = self.env["mail.message"].create({
                    "model": "res.partner", "res_id": partner.id, "body": "Coil received", "author_id": author_id,
                })
                payload = partner._notify_by_web_push_prepare_payload(message)
                self.assertEqual(payload["options"]["icon"], icon)
        self.assertTrue(file_path("jshp_web_branding/static/img/icon_192.png"))
