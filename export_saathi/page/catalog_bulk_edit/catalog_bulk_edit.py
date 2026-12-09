"""Catalog Bulk Edit page — Boss/Manager-only Desk page (Frappe v15).

Page ka kaam sirf UI hai: ek catalog ke items grid me dikhana (photo, naam,
description, price, display order) aur ek Save se whitelisted API
(export_saathi.catalog_bulk_edit.save_catalog_items) tak pahunchana.
Saari validation aur save logic catalog_bulk_edit.py me hai.
Scaffold + API — bench par test karna baki hai.
"""
import frappe


def get_context(context):
    # Desk page khulne se pehle bhi role check — JS me bhi check hai.
    # Administrator (username "Administrator") = system owner, Boss/Manager =
    # business users — teeno ko access hai, baaki kisi ko nahi.
    user = frappe.session.user
    roles = frappe.get_roles(user)
    if (
        user != "Administrator"
        and "ExportSaathi Boss" not in roles
        and "ExportSaathi Manager" not in roles
    ):
        frappe.throw(
            "Catalog Bulk Edit sirf Administrator, Boss ya Manager khol sakta hai.",
            frappe.PermissionError,
        )
    context.title = "Catalog Bulk Edit"
