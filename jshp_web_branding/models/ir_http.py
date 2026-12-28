# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, models
from odoo.tools import LazyTranslate

_lt = LazyTranslate(__name__)

# Texts naming Odoo that the staff can meet, as written in the JavaScript and the XML of each module.
WEBCLIENT_TERMS = {
    "base_import": (
        "If the file contains\n"
        "                    the column names, Odoo can try auto-detecting the\n"
        "                    field corresponding to the column. This makes imports\n"
        "                    simpler especially when the file has many columns.",
        "Odoo Field",
        "Use HH for hours in a 24h system, use II in conjonction with 'p' for a 12h system. "
        "You can use a custom format in addition to the suggestions provided. "
        "Leave empty to let Odoo guess the format (recommended)",
        "Use YYYY to represent the year, MM for the month and DD for the day. "
        "Include separators such as a dot, forward slash or dash. "
        "You can use a custom format in addition to the suggestions provided. "
        "Leave empty to let Odoo guess the format (recommended)",
    ),
    "html_editor": (
        "This type of image is not supported for cropping.<br/>"
        "If you want to crop it, please first download it from the original source and upload it in Odoo.",
        "e.g. https://www.odoo.com",
    ),
    "mail": (
        "Odoo will not send notifications on this device.",
        "Odoo will send notifications on this device!",
    ),
    "web": (
        "Odoo Client Error",
        "Odoo Error",
        "Odoo Network Error",
        "Odoo Push notifications have been blocked. Go to your browser settings to allow them.",
        "Odoo Server Error",
        "Odoo Session Expired",
        "Odoo Warning",
        "Odoo needs your authorization first.",
        "You need to start Odoo with at least two workers to print a pdf version of the reports.",
        "Your Odoo session expired. The current page is about to be refreshed.",
    ),
}
# Same, where another name is not enough.
REWORDED_TERMS = {
    "mail": {
        "Install Odoo": _lt("Install the JSHP app"),
    },
}


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    @api.model
    def _get_translations_for_webclient(self, modules, lang):
        """Name JSHP in the texts of the screens, whatever the language: English also goes through here."""
        translations, lang_params = super()._get_translations_for_webclient(modules, lang)
        env = self.with_context(lang=lang).env if lang else self.env
        for module in WEBCLIENT_TERMS.keys() & translations.keys():
            terms = {message["id"]: message["string"] for message in translations[module]["messages"]}
            for term in WEBCLIENT_TERMS[module]:
                string = terms.get(term, term)
                terms[term] = string.replace("https://www.odoo.com", "https://jshp.com.vn").replace("Odoo", "JSHP")
            for term, string in REWORDED_TERMS.get(module, {}).items():
                terms[term] = env._(string)
            translations[module] = {
                "messages": tuple({"id": term, "string": string} for term, string in terms.items()),
            }
        return translations, lang_params
