import "@web/webclient/user_menu/user_menu_items";
import { registry } from "@web/core/registry";

// "Help" and "My Odoo.com Account" both open odoo.com, where the staff has no account.
const userMenuItems = registry.category("user_menuitems");
userMenuItems.remove("support");
userMenuItems.remove("odoo_account");
