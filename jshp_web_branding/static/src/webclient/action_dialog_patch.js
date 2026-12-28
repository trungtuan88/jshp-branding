import { patch } from "@web/core/utils/patch";
import { ActionDialog } from "@web/webclient/actions/action_dialog";

/** The dialog of an action keeps its own copy of the default title. */
patch(ActionDialog.defaultProps, { title: "JSHP" });
