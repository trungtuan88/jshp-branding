import { registry } from "@web/core/registry";

/** The technical details of an error quote this sentence of the server, which has no translation. */
function serverErrorHandler(env, error, originalError) {
    if (originalError?.message === "Odoo Server Error") {
        originalError.message = "JSHP Server Error";
        error.traceback = error.traceback?.replaceAll("Odoo Server Error", "JSHP Server Error");
    }
    return false; // the standard handlers open the dialog
}

registry.category("error_handlers").add("jshpServerErrorHandler", serverErrorHandler, { sequence: 1 });
