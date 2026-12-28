import { OutOfFocusService } from "@mail/core/common/out_of_focus_service";
import { patch } from "@web/core/utils/patch";

/** A notification shows the robot of Odoo when nobody signs the message. */
patch(OutOfFocusService.prototype, {
    async sendNotification(notification) {
        const icon = notification.icon?.endsWith("/odoobot_transparent.png")
            ? "/jshp_web_branding/static/img/icon_192.png"
            : notification.icon;
        return super.sendNotification({ ...notification, icon });
    },
});
