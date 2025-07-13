frappe.ui.form.on('Quotation', {
    onload: function (frm) {
        set_template_filters(frm);
        set_site_address_display(frm);
    },

    custom_site_address: function(frm) {
        set_site_address_display(frm);
    },
    
    custom_job_type: function (frm) {
        update_templates_and_table(frm);
    },

    custom_job_sub_type: function (frm) {
        update_templates_and_table(frm);
    },

    custom_test_template: function (frm) {
        if (frm.doc.custom_test_template) {
            fetch_tests_by_template(frm.doc.custom_test_template, frm);
        }
    }
});

function set_template_filters(frm) {
    frm.set_query("custom_job_sub_type", function () {
        return {
            filters: {
                job_type: frm.doc.custom_job_type
            }
        };
    });

    frm.set_query("custom_scope_of_work_template", function () {
        return {
            filters: {
                job_type: frm.doc.custom_job_type,
                job_sub_type: frm.doc.custom_job_sub_type
            }
        };
    });

    frm.set_query("custom_test_template", function () {
        return {
            filters: {
                job_type: frm.doc.custom_job_type,
                job_sub_type: frm.doc.custom_job_sub_type
            }
        };
    });
}

function update_templates_and_table(frm) {
    const { custom_job_type, custom_job_sub_type } = frm.doc;

    if (custom_job_type && custom_job_sub_type) {
        frappe.call({
            method: "creator_con.apis.quotation.get_templates_and_tests",
            args: {
                job_type: custom_job_type,
                job_sub_type: custom_job_sub_type
            },
            callback: function (r) {
                const data = r.message || {};

                frm.set_value("custom_scope_of_work_template", data.scope_template || null);
                frm.set_value("custom_test_template", data.test_template || null);

                frm.clear_table("custom_test_table");
                (data.test_details || []).forEach(row => {
                    const child = frm.add_child("custom_test_table");
                    child.tests = row.tests;
                    child.points = row.points;
                    child.test_image =  row.test_image;
                    child.test_description= row.test_description;
                });
                frm.refresh_field("custom_test_table");
            }
        });
    }
}

function fetch_tests_by_template(template_name, frm) {
    frappe.call({
        method: "creator_con.apis.quotation.get_test_details_by_template_name",
        args: {
            template_name: template_name
        },
        callback: function (r) {
            const test_details = r.message || [];

            frm.clear_table("custom_test_table");
            test_details.forEach(row => {
                const child = frm.add_child("custom_test_table");
                child.tests = row.tests;
                child.points = row.points;
                child.test_image =  row.test_image;
                child.test_description= row.test_description;
            });
            frm.refresh_field("custom_test_table");
        }
    });
}

function set_site_address_display(frm) {
    if (frm.doc.custom_site_address) {
        frappe.call({
            method: "frappe.contacts.doctype.address.address.get_address_display",
            args: {
                "address_dict": frm.doc.custom_site_address
            },
            callback: function(r) {
                if (r.message) {
                    frm.set_value("custom_address_of_site", r.message);
                }
            }
        });
    } else {
        frm.set_value("custom_address_of_site", "");
    }
}