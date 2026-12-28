import { Message } from "@mail/core/common/message_model";
import { patch } from "@web/core/utils/patch";

patch(Message.prototype, {
    /** The first message of the #general channel, written by the installation of Odoo, has this subject. */
    update(data) {
        super.update(data);
        if (this.subject === "Welcome to Odoo!") {
            this.subject = "Welcome to JSHP!";
        }
    },
});
