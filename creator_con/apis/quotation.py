import frappe
from frappe.model.naming import make_autoname
from datetime import datetime

def autoname(doc, method=None):
    # Get current year
    current_year = datetime.today().year

    # Normalize job_type to uppercase
    job_type = (doc.custom_job_type or "").strip().upper()

    # Set prefix based on job_type
    if job_type == "AUDIT":
        prefix = f"STR/AUDIT/{current_year}/."
    elif job_type == "PMC":
        prefix = f"STR/PMC/{current_year}/."
    else:
        prefix = f"STR/QUOT/{current_year}/."

    # If this is an amendment
    if doc.amended_from:
        # Extract the base name (remove -R if already amended)
        base = doc.amended_from
        if "-R" in base:
            base = base.split("-R")[0]

        # Count existing revisions for that original quotation
        existing_revisions = frappe.db.count("Quotation", {"amended_from": doc.amended_from})
        revision_no = existing_revisions + 1
        doc.name = f"{base}-R{revision_no}"
    else:
        # New quotation, generate new name
        doc.name = make_autoname(prefix + "###")

@frappe.whitelist()
def get_templates_and_tests(job_type, job_sub_type):
    scope_template = frappe.get_value(
        "Scope of Work",
        {"job_type": job_type, "job_sub_type": job_sub_type},
        "name"
    )

    test_template = frappe.get_value(
        "Test Template",
        {"job_type": job_type, "job_sub_type": job_sub_type},
        "name"
    )

    test_details = []
    if test_template:
        test_details = frappe.get_all(
            "Test Table",
            filters={"parent": test_template, "parenttype": "Test Template"},
            fields=["tests", "points","test_image","test_description"]
        )

    return {
        "scope_template": scope_template,
        "test_template": test_template,
        "test_details": test_details
    }

@frappe.whitelist()
def get_test_details_by_template_name(template_name):
    return frappe.get_all(
        "Test Table",
        filters={"parent": template_name, "parenttype": "Test Template"},
        fields=["tests", "points","test_image","test_description"]
    )
    

@frappe.whitelist()
def create_project_from_quotation(quotation_name):
    quotation = frappe.get_doc("Quotation", quotation_name)

    project = frappe.new_doc("Project")
    project.project_name = f"{quotation.customer_name} - {quotation.name}"
    project.customer = quotation.party_name
    project.custom_quotation = quotation.name
    project.expected_start_date = frappe.utils.nowdate()
    project.expected_end_date = frappe.utils.add_days(frappe.utils.nowdate(), 30)
    project.status = "Open"

    return project.as_dict()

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

