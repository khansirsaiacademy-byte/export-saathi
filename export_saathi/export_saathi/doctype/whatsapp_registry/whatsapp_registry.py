"""WhatsApp Registry — sirf Boss/Manager number add/remove kar sakta hai.
Number 91-prefixed hona chahiye; Inactive karte hi access band (security.py check karta hai).
Roles: Boss, Manager, Merchandiser, Accountant, Sales, Godown, Karigar.
Merchandiser WhatsApp se sirf entry/follow-up draft bhej sakta hai — approve nahi kar sakta,
payment/price/delete uske liye bhi BLOCKED hai."""
import frappe, re
from frappe.model.document import Document
class WhatsAppRegistry(Document):
    def validate(self):
        n = re.sub(r"\D", "", self.whatsapp_number or "")
        if not n.startswith("91") or len(n) != 12:
            frappe.throw("WhatsApp number 91 ke saath 12 digit me likho, jaise 91XXXXXXXXXX (digits only).")
        self.whatsapp_number = n
        if frappe.db.exists("WhatsApp Registry", {"whatsapp_number": n, "status": "Active", "name": ["!=", self.name]}):
            frappe.throw("Ye number pehle se Active registered hai.")
