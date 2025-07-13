import frappe
from frappe.model.document import get_doc
from frappe.utils.pdf import get_pdf
# from frappe.templates.pages.print import get_context

@frappe.whitelist()
def custom_download_pdf(doctype, docname):
    doc = get_doc(doctype, docname)

    html = frappe.get_print(
        doctype=doctype,
        name=docname,
        print_format="Quotation Print Format", 
        doc=doc,
        no_letterhead=0
    )

    pdf = get_pdf(html, options={
        "margin-top": "25mm",
        "margin-bottom": "55mm",
        # "margin-left": "20mm",
        # "margin-right": "20mm"
    })

    frappe.local.response.filename = f"{docname}.pdf"
    frappe.local.response.filecontent = pdf
    frappe.local.response.type = "download"