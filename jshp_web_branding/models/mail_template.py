# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

import re

from odoo import api, models

# The two emails that name Odoo to the colleague who receives them.
INVITATIONS = ("auth_signup.set_password_email", "auth_totp_mail.mail_template_totp_invite")
# In the first one, the paragraph that presents Odoo and the paragraph that links to its tour.
PRESENTATION_REGEX = re.compile(
    r"(?<=>)[^<>]*\bOdoo\b[^<>]*(?:<br\s*/?>\s*){2}"
    r"""[^<>]*<a\b[^>]*\bhref="https://www\.odoo\.com/page/tour\b[^>]*>[^<>]*</a>[^<>]*(?:<br\s*/?>\s*){2}"""
)


class MailTemplate(models.Model):
    _inherit = "mail.template"

    @api.model
    def _render_template(self, template_src, model, res_ids, engine="inline_template", add_context=None, options=None):
        """Invite to JSHP, whatever the language. The text kept in the database does not change."""
        get_id = self.env["ir.model.data"]._xmlid_to_res_id
        if template_src and self.ids in [[get_id(xmlid)] for xmlid in INVITATIONS]:
            source = re.sub(r"\bOdoo\b", "JSHP", PRESENTATION_REGEX.sub("", template_src))
            template_src = type(template_src)(source)
        return super()._render_template(
            template_src, model, res_ids, engine=engine, add_context=add_context, options=options)
