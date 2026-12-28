# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

import re

from odoo import models

# The "Powered by Odoo" line of the standard emails, whatever the language. Any other link to odoo.com stays.
ADVERT = r"""(?<=>)[^<>]*<a\b[^>]*\bhref="https?://www\.odoo\.com\?utm_source=db\b[^>]*>[^<>]*</a>\s*"""
ADVERT_REGEX = re.compile(
    # with the grey strip that holds it
    r"<tr>\s*<td\b[^>]*>\s*<table\b[^>]*>\s*(?:<tbody>\s*)?<tr>\s*<td\b[^>]*>"
    + ADVERT
    + r"</td>\s*</tr>\s*(?:</tbody>\s*)?</table>\s*</td>\s*</tr>"
    # or alone, with the separator of the "Unfollow" link that comes after it
    + "|" + ADVERT + r"""(?:(<span\b[^>]*\bid="mail_unfollow"[^>]*>\s*)\|\s*)?"""
)


class MailMail(models.Model):
    _inherit = "mail.mail"

    def _prepare_outgoing_body(self):
        """Every email goes through here when it leaves, whichever template or layout wrote it."""
        return ADVERT_REGEX.sub(r"\1", super()._prepare_outgoing_body())
