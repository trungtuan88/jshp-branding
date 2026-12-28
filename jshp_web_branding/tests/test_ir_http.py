# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

import polib

from odoo.tests.common import TransactionCase
from odoo.tools import file_path

from odoo.addons.jshp_web_branding.models.ir_http import REWORDED_TERMS, WEBCLIENT_TERMS

TERMS = {module: (*terms, *REWORDED_TERMS.get(module, ())) for module, terms in WEBCLIENT_TERMS.items()}


class TestWebclientTerms(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["res.lang"]._activate_lang("vi_VN")

    def _terms(self, module, lang):
        translations, _params = self.env["ir.http"]._get_translations_for_webclient([module], lang)
        return {message["id"]: message["string"] for message in translations[module]["messages"]}

    def test_terms_still_exist(self):
        """A text reworded by Odoo would silently show Odoo again."""
        for module, terms in TERMS.items():
            with self.subTest(module=module):
                stock = {entry.msgid for entry in polib.pofile(file_path(f"{module}/i18n/{module}.pot"))}
                self.assertLessEqual(set(terms), stock)

    def test_no_term_names_odoo(self):
        for lang in ("en_US", "vi_VN"):
            for module, terms in TERMS.items():
                strings = self._terms(module, lang)
                for term in terms:
                    with self.subTest(lang=lang, module=module, term=term):
                        self.assertNotRegex(strings[term], "(?i)odoo")

    def test_terms_name_jshp(self):
        for module, term, english, vietnamese in (
            ("html_editor", "e.g. https://www.odoo.com", "e.g. https://jshp.com.vn", "vd: https://jshp.com.vn"),
            ("mail", "Install Odoo", "Install the JSHP app", "Cài đặt ứng dụng JSHP"),
            ("web", "Odoo Server Error", "JSHP Server Error", "Lỗi máy chủ JSHP"),
        ):
            with self.subTest(term=term):
                self.assertEqual(self._terms(module, "en_US")[term], english)
                self.assertEqual(self._terms(module, "vi_VN")[term], vietnamese)

    def test_other_terms_are_untouched(self):
        self.assertEqual(self._terms("mail", "vi_VN")["Turn on notifications"], "Bật thông báo")
        self.assertEqual(set(self._terms("mail", "en_US")), set(TERMS["mail"]))
        self.assertFalse(self._terms("bus", "en_US"))
