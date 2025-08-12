# Copyright (c) 2025, Praxon Technovations and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class SiteVisit(Document):
    pass

@frappe.whitelist()
def get_template_table(table_name):
    
    template_doc = frappe.get_doc("Site Visit Child Table", table_name)
    
    rows = []
    for row in template_doc.site_visit_table:  
        rows.append({
            "description": row.description,
            "compliance": row.compliance_yesno,
            "remark": row.remark
        })
    return rows
