# Part of jshp-odoo. See LICENSE file for full copyright and licensing details.

from unittest.mock import patch

from lxml import html

from odoo.tests.common import HttpCase, new_test_user, tagged
from odoo.tools import config, mute_logger

READY_JS = "odoo.isReady === true && !!odoo.__WOWL_DEBUG__"
# The first screen closes the dialogs opened before it shows.
SCREEN_READY_JS = "odoo.isReady === true && !!odoo.__WOWL_DEBUG__.root.env.services.action.currentController"
TAB_TITLE_JS = """
    const { title } = odoo.__WOWL_DEBUG__.root.env.services;
    const check = (expected) => {
        if (document.title !== expected) {
            console.error(`The tab shows "${document.title}" instead of "${expected}"`);
        }
    };
    title.setParts({ action: null });
    check("JSHP");
    title.setCounters({ jshp: 2 });
    check("(2) JSHP");
    title.setParts({ action: "Odoo" });
    check("(2) Odoo");
"""
SCREEN_JS = """
    const { services } = odoo.__WOWL_DEBUG__.root.env;
    const check = (what, value, expected) => {
        if (value !== expected) {
            console.error(`${what}: "${value}" instead of "${expected}"`);
        }
    };
    const wait = async (find) => {
        for (let attempt = 0; attempt < 200; attempt++) {
            const found = find();
            if (found) {
                return found;
            }
            await new Promise((resolve) => setTimeout(resolve, 50));
        }
        throw new Error(`Nothing found by ${find}`);
    };
"""


@tagged("post_install", "-at_install")
class TestWebclient(HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = new_test_user(cls.env, login="web_branding_employee", groups="base.group_user")
        cls.channel = cls.env["discuss.channel"]._create_channel(name="Guests", group_id=None)

    def _open(self, url):
        response = self.url_open(url)
        response.raise_for_status()
        return html.fromstring(response.content)

    def test_login_page(self):
        for list_db in (True, False):
            with self.subTest(list_db=list_db), patch.dict(config.options, {"list_db": list_db}):
                page = self._open("/web/login")
                self.assertEqual(page.findtext(".//title"), "JSHP")
                self.assertFalse(page.xpath("//a[contains(@href, 'odoo.com')]"))
                self.assertEqual(len(page.xpath("//a[@href='/web/database/manager']")), list_db)
                self.assertFalse(page.xpath("//div[contains(@class, 'border-top') and not(*)]"), "Empty footer")

    def test_webclient_page(self):
        self.authenticate(self.user.login, self.user.login)
        page = self._open("/odoo")
        self.assertEqual(page.findtext(".//title"), "JSHP")
        [icon] = page.xpath("//link[@rel='apple-touch-icon']/@href")
        self.assertIn("jshp", icon)
        self.assertEqual(self.url_open(icon).headers["Content-Type"], "image/png")

    def test_guest_page(self):
        page = self._open(self.channel.invitation_url)
        self.assertEqual(page.findtext(".//title"), "JSHP")
        self.assertEqual(
            page.xpath("//link[@rel='shortcut icon']/@href"), ["/jshp_bot_branding/static/img/jshp_logo.png"],
        )

    def test_tab_title_and_user_menu(self):
        self.browser_js("/odoo", TAB_TITLE_JS + """
            const { registry } = odoo.loader.modules.get("@web/core/registry");
            const userMenuItems = registry.category("user_menuitems");
            for (const key of ["support", "odoo_account"]) {
                if (userMenuItems.contains(key)) {
                    console.error(`"${key}" is still in the user menu`);
                }
            }
            for (const key of ["preferences", "log_out"]) {
                if (!userMenuItems.contains(key)) {
                    console.error(`"${key}" is missing in the user menu`);
                }
            }
            console.log("test successful");
        """, ready=READY_JS, login=self.user.login)

    def test_first_message_of_the_general_channel(self):
        general = self.env.ref("mail.channel_all_employees")
        self.browser_js(f"/odoo/discuss?active_id=discuss.channel_{general.id}", SCREEN_JS + """
            (async () => {
                const body = await wait(() => document.querySelector(".o-mail-Message-body"));
                const email = await wait(() => [...body.children].find((child) => child.shadowRoot));
                check("Welcome", email.shadowRoot.textContent.includes("Welcome to the #general channel."), true);
                check("Subject", body.innerText.includes("Welcome to JSHP!"), true);
                check("Stock subject", body.innerText.includes("Odoo"), false);
                console.log("test successful");
            })();
        """, ready=SCREEN_READY_JS, login=self.user.login)

    def test_dialog_without_title(self):
        self.browser_js("/odoo", SCREEN_JS + f"const userId = {self.user.id};" + """
            (async () => {
                const { Dialog } = odoo.loader.modules.get("@web/core/dialog/dialog");
                check("Default title", Dialog.defaultProps.title, "JSHP");
                await services.action.doAction({
                    type: "ir.actions.act_window",
                    res_model: "res.users",
                    res_id: userId,
                    views: [[false, "form"]],
                    target: "new",
                });
                const title = await wait(() => document.querySelector(".modal .modal-title"));
                check("Title of an action", title.innerText, "JSHP");
                console.log("test successful");
            })();
        """, ready=SCREEN_READY_JS, login=self.user.login)

    @mute_logger("odoo.http")
    def test_server_error(self):
        """The details of the dialog, opened by a button, name JSHP too."""
        self.browser_js("/odoo", SCREEN_JS + """
            (async () => {
                services.orm.call("res.users", "has_group", []); // an argument is missing
                (await wait(() => document.querySelector(".o_error_dialog .btn-link"))).click();
                const details = await wait(() => document.querySelector(".o_error_detail"));
                check("Title", details.querySelector("b").innerText, "JSHP Server Error");
                check("Message", details.innerText.includes("RPC_ERROR: JSHP Server Error"), true);
                check("Odoo", details.innerText.includes("Odoo Server Error"), false);
                console.log("test successful");
            })();
        """, ready=SCREEN_READY_JS, login=self.user.login)

    def test_notification_icon(self):
        self.browser_js("/odoo", SCREEN_JS + """
            (async () => {
                const icons = [];
                window.Notification = class {
                    static permission = "granted";
                    constructor(title, { icon }) {
                        icons.push(icon);
                    }
                    addEventListener() {}
                };
                services.multi_tab.isOnMainTab = () => true;
                const message = { message_type: "auto_comment", previewText: "Coil received" };
                const author = { avatarUrl: "/web/image/res.partner/1/avatar_128" };
                services["mail.out_of_focus"].notify({ ...message, localId: 1 });
                services["mail.out_of_focus"].notify({ ...message, localId: 2, author, authorName: "Lan" });
                await wait(() => icons.length === 2);
                check("Icons", icons.sort().join(), "/jshp_web_branding/static/img/icon_192.png," + author.avatarUrl);
                console.log("test successful");
            })();
        """, ready=SCREEN_READY_JS, login=self.user.login)

    def test_page_footer(self):
        self.assertFalse(self.env["ir.qweb"]._render("web.brand_promotion").strip())

    def test_tab_title_of_a_guest(self):
        self.browser_js(
            self.channel.invitation_url,
            TAB_TITLE_JS + 'console.log("test successful");',
            ready=READY_JS,
        )
