# import frappe
# from frappe.model.document import get_doc
# from frappe.utils.pdf import get_pdf
# # from frappe.templates.pages.print import get_context

# @frappe.whitelist()
# def custom_download_pdf(doctype, docname):
#     doc = get_doc(doctype, docname)

#     html = frappe.get_print(
#         doctype=doctype,
#         name=docname,
#         print_format="Quotation Print Format", 
#         doc=doc,
#         no_letterhead=0
#     )

#     pdf = get_pdf(html, options={
#         "margin-top": "25mm",
#         "margin-bottom": "55mm",
#         # "margin-left": "20mm",
#         # "margin-right": "20mm"
#     })

#     frappe.local.response.filename = f"{docname}.pdf"
#     frappe.local.response.filecontent = pdf
#     frappe.local.response.type = "download"


import frappe
from frappe.model.document import get_doc
from frappe.utils.pdf import get_pdf

PRINT_FORMAT_MAP = {
    # "Quotation": "Quotation Print Format",
    "Structure Stability Certificate":"Certificate Print",
    "Supervision":"SUPERVISION LIST",
    "Structural Stability MIDC":"STRUCTURAL STABILITY",
    "Structural Acceptance BMC":"Structural Acceptance BMC",
    "Acceptance Letter MIDC":"Acceptance Letter",
    "Stability Certificate BMC":"Stability Certificate BMC",
    "NMMC Supervision":"NMMC Supervision",
    "PLINTH STABILITY CERTIFICATE":"PLINTH STABILITY CERTIFICATE",
    "TO WHOM SO EVER IT MAY CONCERN":"TO WHOM SO EVER IT MAY CONCERN",
    "Structural Design Adequacy":"Adequacy",
    "Column Location Certificate NMMC":"Column Location Certificate NMMC",
    "Earthquake Stability Certificate":"Earthquake",
    "Structural Supervision Letter":"Structural Supervision Letter",
    "DECLARATION OF STRUCTURAL ENGINEER":"DECLARATION OF STRUCTURAL ENGINEER.",
    "STRUCTURAL STABILITY COMPLETION CERTIFICATE":"STRUCTURAL STABILITY COMPLETION CERTIFICATE",
    "NMMC Acceptance letter":"NMMC Acceptance letter",
    "Structural Lift Certificate":"Structural Lift Certificate", 
    "Factory Form 1" : "Factory Form 1",
    "STRUCTURE APPOINTMENT LETTER":"STRUCTURE APPOINTMENT LETTER",
    "Site Visit":"Site Visit"
}

@frappe.whitelist()
def custom_download_pdf(doctype, docname, letterhead=1):
    doc = get_doc(doctype, docname)

    print_format = PRINT_FORMAT_MAP.get(doctype)
    if not print_format:
        frappe.throw(f"No print format mapped for Doctype: {doctype}")

    html = frappe.get_print(
        doctype=doctype,
        name=docname,
        print_format=print_format,
        doc=doc,
        no_letterhead=not int(letterhead)
    )

    pdf = get_pdf(html, options={
        "margin-top": "25mm",
        "margin-bottom": "59mm",
        "margin-left": "0mm",
        "margin-right": "0mm"
    })

    frappe.local.response.filename = f"{docname}.pdf"
    frappe.local.response.filecontent = pdf
    frappe.local.response.type = "download"
