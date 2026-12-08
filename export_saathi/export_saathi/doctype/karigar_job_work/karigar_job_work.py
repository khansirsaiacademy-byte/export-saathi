"""Karigar Job Work — issued / returned / wastage.
Wastage = issued - returned (auto). WhatsApp/AI entry Draft hi banti hai;
Manager YES ke bina submit nahi hoti (hooks.py -> security.block_whatsapp_submit)."""
import frappe
from frappe.model.document import Document
class KarigarJobWork(Document):
    def validate(self):
        issued = self.qty_issued or 0
        returned = self.qty_returned or 0
        if returned > issued:
            frappe.throw("Qty Returned, Qty Issued se zyada nahi ho sakti.")
        self.wastage_qty = issued - returned
        if self.status in ("Issued", "Returned") and (self.source in ("WhatsApp", "AI Draft")):
            # Draft se seedha Issued nahi — pehle Pending Approval se guzro.
            if not self.approved_by:
                frappe.throw("WhatsApp/AI entry ko pehle Manager approve kare (Approved By bharo).")
