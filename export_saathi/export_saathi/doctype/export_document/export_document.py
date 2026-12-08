"""Export Document — CBM utils/cbm.py se. Print formats: print_formats/ me Jinja templates."""
import frappe
from frappe.model.document import Document
from export_saathi.utils.cbm import cartons_to_cbm
class ExportDocument(Document):
    def validate(self):
        # CBM yahan tabhi bharo jab carton dimensions child table / fields se aayein;
        # Phase 1 me CBM manual + helper se calculate hota hai (utils/cbm.py).
        pass
