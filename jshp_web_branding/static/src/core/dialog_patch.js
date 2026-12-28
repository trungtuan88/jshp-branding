import { Dialog } from "@web/core/dialog/dialog";
import { patch } from "@web/core/utils/patch";

/** A dialog without a title is named "Odoo". */
patch(Dialog.defaultProps, { title: "JSHP" });
