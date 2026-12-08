"""AI draft helper — har module ke liye ek hi rule.

create_ai_draft() sirf DRAFT banata hai (docstatus=0, source='AI Draft').
Ye function kabhi submit / approve / delete nahi karta.
Final karne ke liye human approval zaroori hai (Manager YES / Boss panel se).
"""
import frappe


def create_ai_draft(doctype, data, source_detail="AI Draft"):
    """Create a draft document from AI output. Returns the draft doc name.

    `data` me sirf whitelisted fields hone chahiye — caller validate kare.
    """
    doc = frappe.get_doc({"doctype": doctype, "source": "AI Draft", **data})
    doc.insert(ignore_permissions=False)
    frappe.logger("export_saathi").info(
        "AI draft created: %s %s (%s)", doctype, doc.name, source_detail
    )
    return doc.name


def require_human_approval(doc):
    """True agar doc abhi bhi approval ka wait kar raha hai."""
    return not getattr(doc, "approved_by", None)
