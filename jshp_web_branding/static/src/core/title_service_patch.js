import { titleService } from "@web/core/browser/title_service";
import { patch } from "@web/core/utils/patch";

/** The tab is named "Odoo" while no screen gives it a title, as on the home page. */
patch(titleService, {
    start() {
        const title = super.start(...arguments);
        for (const method of ["setCounters", "setParts"]) {
            const update = title[method];
            title[method] = (values) => {
                update(values);
                if (!Object.keys(title.getParts()).length) {
                    document.title = document.title.replace(/Odoo$/, "JSHP");
                }
            };
        }
        return title;
    },
});
