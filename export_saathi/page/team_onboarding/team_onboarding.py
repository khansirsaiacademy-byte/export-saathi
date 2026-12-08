"""Team Onboarding page — Boss-only Admin Panel (Frappe Desk page).

Page ka kaam sirf UI hai: form dikhana, Team List dikhana, aur Boss ke actions ko
Team Member DocType ke whitelisted methods (onboard / disable / reset / remove) tak
pahunchana. Saari validation aur creation logic team_member.py me hai.
Scaffold only — bench par test karna baki hai.
"""
import frappe


def get_context(context):
    # Desk page khulne se pehle bhi Admin check — JS me bhi check hai.
    # Administrator (username "Administrator") = system owner, Boss (role "ExportSaathi Boss")
    # = business owner — dono ko access hai, baaki kisi ko nahi.
    # Administrator ka password Coolify SERVICE_PASSWORD_ADMIN me hai — value yahan nahi likhi jati.
    user = frappe.session.user
    if user != "Administrator" and "ExportSaathi Boss" not in frappe.get_roles(user):
        frappe.throw("Team Onboarding Admin Panel sirf Administrator ya Boss khol sakta hai.", frappe.PermissionError)
    context.title = "Team Onboarding — Admin Panel"
