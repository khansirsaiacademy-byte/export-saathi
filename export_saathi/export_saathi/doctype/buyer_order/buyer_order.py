"""Buyer-wise order tracking. Payment final sirf web panel se (Accountant/Boss)."""
import frappe
from frappe.model.document import Document
class BuyerOrder(Document):
    def validate(self):
        if self.lc_expiry and self.delivery_date and self.lc_expiry < self.delivery_date:
            frappe.msgprint("LC expiry delivery date se pehle hai — check karo.")
