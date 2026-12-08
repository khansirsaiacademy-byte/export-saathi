"""ExportSaathi hooks — Phase 1 scaffold (Frappe v15)."""
app_name = "export_saathi"
app_title = "ExportSaathi"
app_publisher = "Khan Sir's AI Academy"
app_description = "Moradabad exporters ke liye ERPNext custom app: Karigar job-work, costing, export documents, buyer orders, catalog, WhatsApp registry."
app_email = "khansirsaiacademy@gmail.com"
app_license = "AGPL-3.0"
app_version = "0.1.0"

# Fixtures: roles + permissions export honge taaki har install par same matrix mile.
fixtures = [
    {"dt": "Role", "filters": [["name", "in", [
        "ExportSaathi Boss", "ExportSaathi Manager", "ExportSaathi Accountant",
        "ExportSaathi Sales", "ExportSaathi Godown", "ExportSaathi Merchandiser",
    ]]]},
    {"dt": "Custom DocPerm", "filters": [["parent", "in", [
        "Karigar", "Karigar Job Work", "Metal Rate", "Costing", "Export Document",
        "Buyer Order", "Sample", "Catalog", "Catalog Item", "WhatsApp Registry",
        "Team Member",
    ]]]},
]

doc_events = {
    # WhatsApp / AI se bani entry kabhi seedha submit nahi hoti — draft hi rehti hai.
    "Karigar Job Work": {
        "before_submit": "export_saathi.utils.security.block_whatsapp_submit",
        "on_update": "export_saathi.utils.audit.log_change",
    },
    "Buyer Order": {"on_update": "export_saathi.utils.audit.log_change"},
    "Export Document": {"on_update": "export_saathi.utils.audit.log_change"},
    # Merchandiser drafts (Costing / Sample / Catalog) bhi audit me aate hain; AI drafts kabhi auto-submit nahi hote.
    "Costing": {"on_update": "export_saathi.utils.audit.log_change"},
    "Sample": {"on_update": "export_saathi.utils.audit.log_change"},
    "Catalog": {"on_update": "export_saathi.utils.audit.log_change"},
    # Team Member (Admin Panel): onboarding/disable/reset/remove ke changes audit me aate hain.
    "Team Member": {"on_update": "export_saathi.utils.audit.log_change"},
}

scheduler_events = {
    # Roz subah boss dashboard alerts (stock kam / delivery delay / payment overdue).
    # Sirf n8n/WhatsApp alert bhejta hai; koi entry final nahi karta.
    "daily": ["export_saathi.dashboard.boss_dashboard.send_daily_alerts"],
}

# Print formats (Jinja) — print_formats/ me hain, DocType par attach honge.
