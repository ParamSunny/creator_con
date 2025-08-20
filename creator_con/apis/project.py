import frappe
from frappe.model.naming import make_autoname

def autoname(doc, method=None):
    # Normalize job_type to uppercase
    job_type = (doc.custom_job_type or "").strip().upper()

    # Set prefix based on job_type
    if job_type == "AUDIT":
        prefix = "REPORT-"
    elif job_type == "PMC":
        prefix = "PMC-"
    else:
        prefix = "JOB-"

    # New project, generate new name with prefix + number
    doc.name = make_autoname(prefix + ".###")
