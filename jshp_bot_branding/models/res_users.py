# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

import base64

from markupsafe import Markup

from odoo import api, models
from odoo.tools import file_open


class ResUsers(models.Model):
    _inherit = "res.users"

    @api.model
    def _apply_jshp_bot_identity(self):
        bot = self.env.ref("base.partner_root")
        with file_open("jshp_bot_branding/static/img/jshp_logo.png", "rb") as logo:
            bot.write({"name": "JSHPBot", "image_1920": base64.b64encode(logo.read())})
        if bot.email == "odoobot@example.com":
            bot.email = "jshpbot@example.com"

    def _init_odoobot(self):
        """Send the same greeting as the stock bot, without naming Odoo.

        ``super()`` is not called: the message leaves for the browser as soon as it is posted,
        so correcting it afterwards would still show the stock text.
        """
        self.ensure_one()
        bot = self.env.ref("base.partner_root")
        channel = self.env["discuss.channel"]._get_or_create_chat([bot.id, self.partner_id.id])
        greeting = Markup('%s<br/>%s<br/><b>%s</b> <span class="o_odoobot_command">:)</span>') % (
            self.env._("Hello,"),
            self.env._(
                "This chat helps employees collaborate efficiently. I'm here to help you discover its features."
            ),
            self.env._("Try to send me an emoji"),
        )
        channel.sudo().message_post(
            author_id=bot.id,
            body=greeting,
            message_type="comment",
            silent=True,
            subtype_xmlid="mail.mt_comment",
        )
        self.sudo().odoobot_state = "onboarding_emoji"
        return channel
