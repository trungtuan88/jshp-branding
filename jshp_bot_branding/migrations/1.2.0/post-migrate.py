# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.


def migrate(cr, version):
    # 1.1.x kept two base64 images in System Parameters.
    cr.execute(
        "DELETE FROM ir_config_parameter WHERE key IN %s",
        [("jshp_bot_branding.original_avatar", "jshp_bot_branding.applied_avatar")],
    )
