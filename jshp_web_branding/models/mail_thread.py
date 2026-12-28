# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from odoo import models


class MailThread(models.AbstractModel):
    _inherit = "mail.thread"

    def _notify_by_web_push_prepare_payload(self, message, msg_vals=False, force_record_name=False):
        """Show the JSHP logo when nobody signs the message."""
        payload = super()._notify_by_web_push_prepare_payload(
            message, msg_vals=msg_vals, force_record_name=force_record_name)
        if payload["options"]["icon"] == "/web/static/img/odoo-icon-192x192.png":
            payload["options"]["icon"] = "/jshp_web_branding/static/img/icon_192.png"
        return payload
