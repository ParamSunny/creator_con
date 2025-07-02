import frappe
from frappe.model.naming import make_autoname
from datetime import datetime

def autoname(doc, method=None):
    # Get year dynamically
    current_year = datetime.today().year

    # Get job type in upper case
    job_type = (doc.custom_job_type or "").strip().upper()

    # Decide prefix based on job_type
    if job_type == "AUDIT":
        prefix = f"STR/AUDIT/{current_year}/."
    elif job_type == "PMC":
        prefix = f"STR/PMC/{current_year}/."
    else:
        prefix = f"STR/QUOT/{current_year}/."

    # Generate base name using counter
    base_name = make_autoname(prefix + "###")

    # Check if it's an amendment
    if doc.amended_from:
        # Get existing revision count
        existing_revisions = frappe.get_all(
            "Quotation",
            filters={"amended_from": doc.amended_from},
            fields=["name"]
        )
        revision_count = len(existing_revisions) + 1
        doc.name = f"{base_name}-R{revision_count}"
    else:
        doc.name = base_name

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
            fields=["tests", "points"]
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
        fields=["tests", "points"]
    )
