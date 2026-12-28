# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from odoo import models


class MailBot(models.AbstractModel):
    _inherit = "mail.bot"

    def _get_answer(self, channel, body, values, command=False):
        answer = super()._get_answer(channel, body, values, command=command)
        if isinstance(answer, list):
            return [self._rebrand(item) for item in answer]
        return self._rebrand(answer) if answer else answer

    def _rebrand(self, text):
        if "www.odoo.com" in text:
            # The stock help only sends the reader to the documentation and videos of Odoo.
            return self.env._(
                "Unfortunately, I'm just a bot 😞 I don't understand! "
                "If you need help, please contact your administrator."
            )
        # Replace after translation; str.replace also preserves Markup safety.
        return text.replace("Odoo", "JSHP")
