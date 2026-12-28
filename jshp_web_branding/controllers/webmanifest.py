# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from odoo.addons.web.controllers import webmanifest


class WebManifest(webmanifest.WebManifest):

    def _get_webmanifest(self):
        manifest = super()._get_webmanifest()
        if manifest["name"] == "Odoo":  # an administrator may have chosen another name in the settings
            manifest["name"] = "JSHP"
        manifest.update(
            background_color="#ffffff",
            theme_color="#71639e",  # same as the navigation bar
            icons=[{
                "src": f"/jshp_web_branding/static/img/icon_{size}.png",
                "sizes": f"{size}x{size}",
                "type": "image/png",
            } for size in (192, 512)],
        )
        return manifest

    def _icon_path(self):
        return "jshp_web_branding/static/img/icon_192.png"

    def _get_service_worker_content(self):
        # A browser downloads the offline page again only when this script changes. Without a difference,
        # the devices that already opened Odoo would keep the stock page. Increase the number with the page.
        return f"{super()._get_service_worker_content()}\n// JSHP offline page 2\n"
