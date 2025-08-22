# Copyright (c) 2025, Praxon Technovations and contributors
# For license information, please see license.txt

# import frappe
# Copyright (c) 2025, Praxon Technovations and Contributors
# See license.txt

# import frappe
# Copyright (c) 2025, Praxon Technovations and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.contacts.doctype.address.address import get_address_display
class TOWHOMSOEVERITMAYCONCERN(Document):
    def before_save(self):

        if self.site_address_template:
            address = frappe.get_doc("Address", self.site_address_template)
            self.site_address = get_address_display(address.as_dict()).replace("<br>", "\n")
            