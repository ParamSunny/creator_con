import frappe
from frappe.model.document import get_doc
from frappe.utils.pdf import get_pdf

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
#         "margin-bottom": "58mm",
#         "margin-left": "0mm",
#         "margin-right": "0mm"
#     })

#     frappe.local.response.filename = f"{docname}.pdf"
#     frappe.local.response.filecontent = pdf
#     frappe.local.response.type = "download"

@frappe.whitelist()
def custom_download_pdf(doctype, docname, letterhead=1):
    doc = get_doc(doctype, docname)
    no_letterhead = 0 if int(letterhead) else 1
    html = frappe.get_print(
        doctype=doctype,
        name=docname,
        print_format="Quotation Print Format",
        doc=doc,
        no_letterhead=no_letterhead
    )
    pdf = get_pdf(html, options={
        "margin-top": "25mm",
        "margin-bottom": "58mm",
        "margin-left": "0mm",
        "margin-right": "0mm"
    })
    frappe.local.response.filename = f"{docname}.pdf"
    frappe.local.response.filecontent = pdf
    frappe.local.response.type = "download"
