"""Costing helper — utils/costing.py se calculate hota hai. Final price boss hi tay karta hai."""
import frappe
from frappe.model.document import Document
from export_saathi.utils.costing import calculate_costing
class Costing(Document):
    def validate(self):
        r = calculate_costing(self.metal_cost or 0, self.labour_cost or 0, self.plating_cost or 0,
                              self.packing_cost or 0, self.freight_cost or 0, self.margin_pct or 0)
        self.total_cost = r["total_cost"]
        self.selling_price = r["selling_price"]
