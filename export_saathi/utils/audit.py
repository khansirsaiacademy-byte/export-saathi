"""Audit log — kisne entry bheji, kisne approve ki, kab final hui.
Frappe ka track_changes + Version log use hota hai; ye helper n8n log ke liye hai."""
import frappe
def log_change(doc, method=None):
    frappe.logger("export_saathi").info(
        "ExportSaathi change: %s %s by %s (source=%s)",
        doc.doctype, doc.name, frappe.session.user, getattr(doc, "source", "Web Panel"))
