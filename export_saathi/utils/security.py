"""Security — WhatsApp registry check + blocked actions (blueprint p10-11).

Rules (kabhi bypass mat karo):
- WhatsApp se aane wali har entry pehle Draft banti hai; Manager YES ke bina submit nahi hoti.
- Payment final, price change, delete — WhatsApp se BLOCKED, sirf web panel se.
- Sirf Active registered number hi operate kar sakta hai.
"""
import frappe

BLOCKED_ON_WHATSAPP = ("payment_final", "price_change", "delete")

def is_registered_number(number):
    """91-prefixed digits only. Returns registry doc or None."""
    import re
    n = re.sub(r"\D", "", number or "")
    if not n.startswith("91"):
        return None
    return frappe.db.get_value("WhatsApp Registry",
        {"whatsapp_number": n, "status": "Active"}, ["name", "person_name", "role"], as_dict=True)

def check_whatsapp_action(number, action):
    """n8n se call hota hai. Returns (allowed: bool, reason: str)."""
    reg = is_registered_number(number)
    if not reg:
        return False, "Aap registered nahi ho, boss se contact karo"
    if action in BLOCKED_ON_WHATSAPP:
        return False, "Ye kaam WhatsApp se nahi hota, sirf web panel se hoga"
    return True, reg["role"]

def block_whatsapp_submit(doc, method=None):
    """DocType hook: WhatsApp/AI source wali entry bina approval ke submit nahi hogi."""
    if getattr(doc, "source", None) in ("WhatsApp", "AI Draft") and not getattr(doc, "approved_by", None):
        frappe.throw("WhatsApp/AI entry ko pehle Manager approve kare (Draft -> YES).")
