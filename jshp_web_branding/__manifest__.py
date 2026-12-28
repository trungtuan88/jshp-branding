# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.
{
    "name": "JSHP Web Branding",
    "version": "1.0.0",
    "summary": "JSHP name and logo on the pages, messages and emails that the staff sees",
    "author": "NTT",
    "website": "https://jshp.com.vn",
    "license": "LGPL-3",
    "depends": ["jshp_bot_branding", "web_responsive"],
    "data": [
        "views/discuss_public_templates.xml",
        "views/res_partner_views.xml",
        "views/res_users_views.xml",
        "views/webclient_templates.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "jshp_web_branding/static/src/**/*",
        ],
        "mail.assets_public": [
            "jshp_web_branding/static/src/core/**/*",
        ],
    },
    "installable": True,
}
