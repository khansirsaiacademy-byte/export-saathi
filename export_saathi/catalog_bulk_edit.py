"""Catalog Bulk Edit — whitelisted server API (Frappe v15).

Ek catalog ke saare items ek grid me edit karo: photo (Item.image), naam
(Item.item_name), description (Item.description), price (Catalog Item
price_override) aur display order (Catalog Item display_order). Ek Save se sab.

Sirf ExportSaathi Boss / Manager (ya Administrator) — direct editing hai, isliye
draft/approval rule yahan nahi lagta. Delete kabhi nahi hota: sirf update.
Item save `ignore_permissions=True` se hota hai kyunki app ke Manager role ke paas
standard Item DocType par DocPerm nahi hai; authorization role gate + Catalog
write permission se hoti hai (neeche _check_allowed dekho).
"""
import json

import frappe

BULK_EDIT_ROLES = ("ExportSaathi Boss", "ExportSaathi Manager")


def _check_allowed():
    """Boss/Manager ya Administrator hi bulk edit kar sakta hai."""
    user = frappe.session.user
    if user == "Administrator":
        return
    if not set(frappe.get_roles(user)).intersection(BULK_EDIT_ROLES):
        frappe.throw(
            "Catalog Bulk Edit sirf Boss ya Manager khol sakta hai.",
            frappe.PermissionError,
        )


@frappe.whitelist()
def list_catalogs():
    """Bulk-edit page ka picker: catalogs ki list (permission-filtered)."""
    _check_allowed()
    return frappe.get_all(
        "Catalog",
        fields=["name", "catalog_name", "buyer", "currency", "status"],
        order_by="modified desc",
        limit_page_length=50,
    )


@frappe.whitelist()
def get_catalog_items(catalog):
    """Ek catalog ki rows: photo, naam, description, price, display order.

    price_override khali ho to effective price Item.standard_rate hota hai;
    dono alag-alag bheje jate hain taaki save sirf override likhe.
    """
    _check_allowed()
    if not catalog:
        frappe.throw("Catalog chahiye.")
    doc = frappe.get_doc("Catalog", catalog)
    if not frappe.has_permission("Catalog", "read", doc):
        frappe.throw(
            "Is catalog ko dekhne ki permission nahi hai.", frappe.PermissionError
        )

    rows = []
    for row in doc.items:
        item = frappe.get_doc("Item", row.item) if row.item else None
        rows.append(
            {
                "row_name": row.name,
                "item": row.item,
                "item_name": item.item_name if item else row.item,
                "description": item.description if item else "",
                "image": frappe.utils.get_url(item.image)
                if item and item.image
                else "",
                "standard_rate": item.standard_rate if item else 0,
                "price_override": row.price_override,
                "display_order": row.display_order or 1,
            }
        )
    return {
        "catalog": {
            "name": doc.name,
            "catalog_name": doc.catalog_name,
            "buyer": doc.buyer,
            "currency": doc.currency,
            "show_prices": doc.show_prices,
            "version": doc.version,
            "status": doc.status,
        },
        "items": rows,
    }


@frappe.whitelist()
def save_catalog_items(catalog, rows):
    """Grid ki saari rows ek saath save karo. Koi delete nahi hota."""
    _check_allowed()
    if isinstance(rows, str):
        rows = json.loads(rows)
    if not isinstance(rows, list) or not rows:
        frappe.throw("Save karne ke liye koi row nahi mili.")
    doc = frappe.get_doc("Catalog", catalog)
    if not frappe.has_permission("Catalog", "write", doc):
        frappe.throw(
            "Is catalog ko edit karne ki permission nahi hai.", frappe.PermissionError
        )

    by_name = {row.name: row for row in doc.items}
    catalog_changed = False
    updated_items = 0
    updated_rows = 0

    for r in rows:
        if not isinstance(r, dict):
            frappe.throw("Galat row data mila.")
        child = by_name.get(r.get("row_name"))
        if not child:
            frappe.throw(
                "Row {} is catalog me nahi hai — save ruka.".format(r.get("row_name"))
            )

        # Price override (khali = override hat jata hai, Item rate lagta hai).
        raw_price = r.get("price_override")
        price_val = None
        if raw_price not in (None, ""):
            try:
                price_val = float(raw_price)
            except (TypeError, ValueError):
                frappe.throw(
                    "Price galat hai ({}): number bharo.".format(child.item)
                )
            if price_val < 0:
                frappe.throw("Price 0 se kam nahi ho sakta ({}).".format(child.item))
        if child.price_override != price_val:
            child.price_override = price_val
            catalog_changed = True
            updated_rows += 1

        # Display order (1 se kam nahi).
        try:
            order = int(r.get("display_order") or 1)
        except (TypeError, ValueError):
            order = 1
        if order < 1:
            order = 1
        if child.display_order != order:
            child.display_order = order
            catalog_changed = True
            updated_rows += 1

        # Item master: naam, description, photo.
        item = frappe.get_doc("Item", child.item)
        item_changed = False
        name = (r.get("item_name") or "").strip()
        if name and name != item.item_name:
            item.item_name = name
            item_changed = True
        desc = r.get("description") or ""
        if desc != (item.description or ""):
            item.description = desc
            item_changed = True
        image = (r.get("image") or "").strip()
        if image != (item.image or ""):
            item.image = image or None
            item_changed = True
        if item_changed:
            # ignore_permissions: Manager ke paas standard Item par DocPerm nahi
            # hai; authorization upar role gate + Catalog write se ho chuki hai.
            item.save(ignore_permissions=True)
            updated_items += 1

    if catalog_changed:
        doc.save()
    frappe.db.commit()
    return {
        "status": "Saved",
        "updated_items": updated_items,
        "updated_rows": updated_rows,
    }
