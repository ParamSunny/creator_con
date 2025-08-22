// Copyright (c) 2025, Praxon Technovations and contributors
// For license information, please see license.txt

// frappe.ui.form.on("TO WHOM SO EVER IT MAY CONCERN", {
// 	refresh(frm) {

// 	},
// });
// Copyright (c) 2025, Praxon Technovations and contributors
// For license information, please see license.txt
// frappe.ui.form.on("TO WHOM SO EVER IT MAY CONCERN", {
//     refresh: function(frm) {
//         frm.trigger("toggle_fields");

//         // Apply filter on site_address_template based on customer
//         frm.set_query("site_address_template", function() {
//             return {
//                 filters: {
//                     link_doctype: "Customer",
//                     link_name: frm.doc.customer || ""  // Filter by selected customer
//                 }
//             };
//         });
//     },

frappe.ui.form.on("TO WHOM SO EVER IT MAY CONCERN", {
    refresh: function(frm) {
        frm.trigger("toggle_fields");
    },

    project: function(frm) {
        frm.trigger("toggle_fields");
    },

    site_address_template: function(frm) {
        frm.trigger("toggle_fields");
    },

    toggle_fields: function(frm) {
        if (frm.doc.project) {
            // Project selected → hide site_address_template
            frm.set_df_property("site_address_template", "hidden", 1);
            frm.set_df_property("project", "hidden", 0);
        } 
        else if (frm.doc.site_address_template) {
            // Site Address Template selected → hide project
            frm.set_df_property("project", "hidden", 1);
            frm.set_df_property("site_address_template", "hidden", 0);
        } 
        else {
            // If none selected → show both
            frm.set_df_property("project", "hidden", 0);
            frm.set_df_property("site_address_template", "hidden", 0);
        }
    }
});
frappe.ui.form.on("TO WHOM SO EVER IT MAY CONCERN", {
    site_address_template: function(frm) {
        if (!frm.doc.project && frm.doc.site_address_template) {
            frappe.call({
                method: "frappe.contacts.doctype.address.address.get_address_display",
                args: { address_dict: frm.doc.site_address_template },
                callback: function(r) {
                    if (r.message) {
                        frm.set_value("site_address", r.message.replace(/<br\s*\/?>/gi, "\n"));
                    }
                }
            });
        }
    }
});
  