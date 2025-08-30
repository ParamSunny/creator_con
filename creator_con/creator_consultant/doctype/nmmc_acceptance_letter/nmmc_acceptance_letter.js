// Copyright (c) 2025, Praxon Technovations and contributors
// For license information, please see license.txt

frappe.ui.form.on("NMMC Acceptance letter", {
    refresh: toggle_fields,
    project: toggle_fields,
    site_address_template: toggle_fields,
});

function toggle_fields(frm) {
    let show_project = !frm.doc.site_address_template;
    let show_site_address = !frm.doc.project;

    frm.set_df_property("project", "hidden", !show_project);
    frm.set_df_property("site_address_template", "hidden", !show_site_address);
}


frappe.ui.form.on("NMMC Acceptance letter", {
	  site_address_template: function(frm) {
        if(!frm.doc.project && frm.doc.site_address_template) {
            frappe.call({
                method: "frappe.contacts.doctype.address.address.get_address_display",
                args: { address_dict: frm.doc.site_address_template },
                callback: function(r) {
                    if (r.message) {
                        frm.set_value("site_address", r.message);
                    }
                }
            })
        }
    }
});
