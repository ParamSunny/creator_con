// Copyright (c) 2025, Praxon Technovations and contributors
// For license information, please see license.txt

frappe.ui.form.on('Site Visit', {
    table_template: function(frm) {
        if (frm.doc.table_template) {
            frappe.call({
                method: "creator_con.creator_consultant.doctype.site_visit.site_visit.get_template_table",
                args: {
                    table_name: frm.doc.table_template
                },
                callback: function(r) {
                    if (r.message) {              
                        frm.clear_table("site_visit_table");    
                        r.message.forEach(function(row) {
                            let child = frm.add_child("site_visit_table");
                            child.description = row.description;
                        });
                        frm.refresh_field("site_visit_table");
                    }
                }
            });
        }
    }
});

