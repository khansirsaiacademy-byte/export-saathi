"""Boss dashboard (basic, Phase 1) — READ-ONLY queries, safe Frappe API only.
Subah ka WhatsApp summary n8n ko bhejta hai; koi entry final nahi karta.
"""
import frappe

@frappe.whitelist()
def get_boss_summary():
    """Returns: aaj ka maal, pending payment, late orders, karigar ke paas pada maal."""
    # NOTE: bench install ke baad hi chalega — abhi NOT TESTED.
    return {
        "pending_payment": frappe.db.sql(
            "SELECT customer, SUM(outstanding_amount) AS amt FROM `tabSales Invoice` "
            "WHERE docstatus=1 AND outstanding_amount > 0 GROUP BY customer ORDER BY amt DESC LIMIT 10",
            as_dict=True),
        "late_orders": frappe.db.sql(
            "SELECT name, customer, delivery_date FROM `tabSales Order` "
            "WHERE docstatus=1 AND status NOT IN ('Completed','Cancelled') "
            "AND delivery_date < CURDATE() ORDER BY delivery_date LIMIT 10", as_dict=True),
        "karigar_pending": frappe.db.sql(
            "SELECT karigar, SUM(qty_issued - qty_returned) AS pending_qty FROM `tabKarigar Job Work` "
            "WHERE status IN ('Issued','Partially Returned') GROUP BY karigar ORDER BY pending_qty DESC LIMIT 10",
            as_dict=True),
        "takada_pending": frappe.db.sql(
            "SELECT name, karigar, item, expected_return_date, last_followup_date, vendor_reply, takada_by "
            "FROM `tabKarigar Job Work` "
            "WHERE status IN ('Issued','Partially Returned') "
            "AND (vendor_reply IS NULL OR vendor_reply != 'Tayar hai') "
            "ORDER BY expected_return_date LIMIT 10",
            as_dict=True),
    }

def send_daily_alerts():
    """Scheduler hook — daily. n8n webhook ko summary bhejta hai (URL env/Settings se, yahan hardcode nahi)."""
    frappe.logger("export_saathi").info("Daily boss alerts: summary ready (n8n send — configure webhook in settings).")
