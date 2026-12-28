# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, models


class ResUsers(models.Model):
    _inherit = "res.users"

    @api.model
    def fields_get(self, allfields=None, attributes=None):
        """Reword the notification preference ("In Odoo"), whatever the language.

        The label is not overridden on the field: upgrading another module that extends the users
        would write the stock label back into the database.
        """
        fields = super().fields_get(allfields, attributes)
        field = fields.get("notification_type", {})
        if field.get("selection"):
            field["selection"] = [
                (value, self.env._("In the system") if value == "inbox" else label)
                for value, label in field["selection"]
            ]
        if field.get("help"):
            field["help"] = self.env._(
                "Policy on how to handle Chatter notifications:\n"
                "- By Emails: notifications are sent to your email address\n"
                "- In the system: notifications appear in your inbox in the system"
            )
        return fields
