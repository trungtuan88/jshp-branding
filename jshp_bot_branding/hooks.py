# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

import base64

from odoo.tools import file_open


def uninstall_hook(env):
    """Give the bot its stock identity back, unless someone customised it since."""
    bot = env.ref("base.partner_root")
    if bot.name == "JSHPBot":
        bot.name = "OdooBot"
    if bot.email == "jshpbot@example.com":
        bot.email = "odoobot@example.com"
    with file_open("jshp_bot_branding/static/img/jshp_logo.png", "rb") as logo:
        applied = base64.b64encode(logo.read())
    if bot.image_1920 == applied:
        with file_open("mail/static/src/img/odoobot.png", "rb") as stock:
            bot.image_1920 = base64.b64encode(stock.read())
