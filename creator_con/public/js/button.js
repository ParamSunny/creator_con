const custom_pdf_print_format_map = {
    // "Quotation": "Quotation Print Format",
    "Structure Stability Certificate":"Certificate Print",
    "Supervision":"SUPERVISION LIST",
    "Structural Stability MIDC":"STRUCTURAL STABILITY",
    "Structural Acceptance BMC":"Structural Acceptance BMC",
    "Acceptance Letter MIDC":"Acceptance Letter",
    "Structural Design Adequacy":"Adequacy",
    "Stability Certificate BMC":"Stability Certificate BMC",
    "PLINTH STABILITY CERTIFICATE":"PLINTH STABILITY CERTIFICATE",
    "TO WHOM SO EVER IT MAY CONCERN":"TO WHOM SO EVER IT MAY CONCERN",
    "NMMC Supervision":"NMMC Supervision",
    "Column Location Certificate NMMC":"Column Location Certificate NMMC",
    "Earthquake Stability Certificate":"Earthquake",
    "Structural Supervision Letter":"Structural Supervision Letter",
    "DECLARATION OF STRUCTURAL ENGINEER":"DECLARATION OF STRUCTURAL ENGINEER.",
    "STRUCTURAL STABILITY COMPLETION CERTIFICATE":"STRUCTURAL STABILITY COMPLETION CERTIFICATE",
    "NMMC Acceptance letter":"NMMC Acceptance letter",
    "Structural Lift Certificate":"Structural Lift Certificate",
    "Factory Form 1":"Factory Form 1",
    "STRUCTURE APPOINTMENT LETTER":"STRUCTURE APPOINTMENT LETTER",
    "Site Visit":"Site Visit"
};

frappe.ui.form.on(cur_frm.doctype, {
    refresh(frm) {
        if (frm.is_new()) return;

        const print_format = custom_pdf_print_format_map[frm.doctype];
        if (!print_format) return;

        frm.add_custom_button('Download PDF', () => {
            const dialog = new frappe.ui.Dialog({
                title: 'Download PDF Options',
                fields: [
                    {
                        label: 'Include Footer?',
                        fieldname: 'include_footer',
                        fieldtype: 'Check',
                        default: 1
                    }
                ],
                primary_action_label: 'Download',
                primary_action(values) {
                    const with_footer = values.include_footer ? 1 : 0;
                    const url = `/api/method/creator_con.apis.print_format.custom_download_pdf`+
                        `?doctype=${frm.doctype}&docname=${frm.doc.name}&letterhead=${with_footer}`;
                    window.open(url, '_blank');
                    dialog.hide();
                }
            });
            dialog.show();
        });
    }
});

