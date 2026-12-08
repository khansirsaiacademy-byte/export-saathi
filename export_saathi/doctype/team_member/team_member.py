"""Team Member — Admin Panel (Boss only) onboarding logic.

Flow (ADMIN_PANEL.md dekho):
  Pehle Administrator login karta hai (username "Administrator", password Coolify
  SERVICE_PASSWORD_ADMIN se — value kahin nahi likhi jati), phir Team Member banata hai.
  Administrator form bharta hai (Team Onboarding page) -> Team Member doc banta hai (Pending)
  -> Boss "Onboard" dabata hai + initial password dialog me deta hai
  -> ek flow me banta hai: ERPNext User (+ role) + WhatsApp Registry entry
     + Email Account placeholder/record + audit log entry.
Password kabhi Team Member doc me save nahi hota, kabhi WhatsApp par nahi bheja jata,
kabhi log me nahi likha jata. Administrator/Boss ko password member ko alag, surakshit tareeke se dena hai
(web panel login par first-login par change karne ko kaho — Frappe me "Force Reset Password"
ka option hai, live setup me wahi use karo).
"""
import re

import frappe
from frappe import _
from frappe.model.document import Document

# Job Profile (Admin Panel dropdown) -> ERPNext Role (fixtures/roles.json)
JOB_PROFILE_TO_ROLE = {
    "Boss": "ExportSaathi Boss",
    "Manager": "ExportSaathi Manager",
    "Merchandiser": "ExportSaathi Merchandiser",
    "Accountant": "ExportSaathi Accountant",
    "Sales": "ExportSaathi Sales",
    "Godown": "ExportSaathi Godown",
    "Karigar": "ExportSaathi Godown",
}

# Karigar ka web login Godown role se hota hai — usko sirf apna Karigar Job Work dikhega
# (User Permission se, live setup me Boss lagayega). Registry me uska Role "Karigar" rehta hai.
JOB_PROFILE_TO_REGISTRY_ROLE = {
    "Boss": "Boss",
    "Manager": "Manager",
    "Merchandiser": "Merchandiser",
    "Accountant": "Accountant",
    "Sales": "Sales",
    "Godown": "Godown",
    "Karigar": "Karigar",
}

FREE_MAIL_DOMAINS = ("gmail.com", "googlemail.com", "outlook.com", "hotmail.com",
                     "live.com", "yahoo.com", "yahoo.in", "rediffmail.com")


def normalize_whatsapp_number(number):
    """Digits only; 91-prefixed 12 digits hona chahiye. Warna None."""
    n = re.sub(r"\D", "", number or "")
    if len(n) == 10 and n[0] in "6789":
        # 10-digit Indian number diya ho to 91 lagana Boss ke haath me hai — yahan guess nahi karte.
        return None
    if len(n) == 12 and n.startswith("91"):
        return n
    return None


def validate_custom_domain_email(email):
    """Custom-domain email hi chalegi. Free mail domain block hai."""
    email = (email or "").strip().lower()
    if "@" not in email:
        return False
    domain = email.rsplit("@", 1)[1]
    if not domain or "." not in domain:
        return False
    return domain not in FREE_MAIL_DOMAINS


def _require_admin():
    """Admin Panel ke saare actions sirf Administrator ya Boss kar sakte hain.

    Administrator (username "Administrator", System Manager) = system owner.
    Boss (apna user, role "ExportSaathi Boss") = business owner.
    Dono ko Admin Panel ka access hai, baaki kisi ko nahi.
    Administrator ka password Coolify SERVICE_PASSWORD_ADMIN me hai — uski value
    yahan kahin nahi likhi jayegi.
    """
    user = frappe.session.user
    if user == "Administrator" or "ExportSaathi Boss" in frappe.get_roles(user):
        return
    frappe.throw(_("Ye kaam sirf Administrator ya Boss kar sakta hai."))


def _audit(action, member_name, detail=""):
    frappe.logger("export_saathi").info(
        "Team Onboarding %s: %s by %s %s", action, member_name, frappe.session.user, detail)


class TeamMember(Document):
    def validate(self):
        # 1. WhatsApp number: 91-prefixed 12 digits, duplicate check (Registry + Team Member).
        n = normalize_whatsapp_number(self.whatsapp_number)
        if not n:
            frappe.throw(_("WhatsApp Number galat hai — 91 ke saath 12 digits likho, jaise 91XXXXXXXXXX."))
        self.whatsapp_number = n
        for doctype, field in (("WhatsApp Registry", "whatsapp_number"),
                               ("Team Member", "whatsapp_number")):
            existing = frappe.db.get_value(doctype, {field: n, "status": "Active"}, "name")
            if existing and existing != self.name:
                frappe.throw(_("Ye WhatsApp Number pehle se registered hai: {0}").format(existing))

        # 2. Email: custom-domain hi chalegi.
        if not validate_custom_domain_email(self.email):
            frappe.throw(_("Email custom-domain ki honi chahiye — Gmail / Outlook / Yahoo id nahi chalegi."))

        # 3. Karigar skill sirf Karigar profile ke liye zaroori hai.
        if self.job_profile == "Karigar" and not self.karigar_skill:
            frappe.throw(_("Job Profile Karigar hai to Karigar Skill bharna zaroori hai."))
        if self.job_profile != "Karigar":
            self.karigar_skill = None


def _create_user(member, initial_password):
    """ERPNext User banao: email = login id, alag password, role Job Profile se."""
    if frappe.db.exists("User", member.email):
        user = frappe.get_doc("User", member.email)
        if not user.enabled:
            user.enabled = 1
    else:
        user = frappe.new_doc("User")
        user.email = member.email
        user.first_name = member.full_name
    role = JOB_PROFILE_TO_ROLE[member.job_profile]
    if role not in [r.role for r in user.roles]:
        user.append("roles", {"role": role})
    user.enabled = 1
    # Password: Frappe ke User doc par set hota hai, hash hoke store hota hai.
    # Ye value yahan se aage kahin save/log nahi hoti.
    user.new_password = initial_password
    user.save(ignore_permissions=True)
    return user.name


def _create_registry_entry(member):
    reg = frappe.new_doc("WhatsApp Registry")
    reg.person_name = member.full_name
    reg.whatsapp_number = member.whatsapp_number
    reg.role = JOB_PROFILE_TO_REGISTRY_ROLE[member.job_profile]
    reg.status = "Active"
    reg.linked_user = member.email
    reg.registered_by = frappe.session.user
    reg.registered_on = frappe.utils.today()
    reg.insert(ignore_permissions=True)
    return reg.name


def _create_email_account_record(member):
    """Email Account placeholder/record.

    Frappe mailbox nahi banata — mailbox pilot exporter ke domain/mail-host par pehle se
    hona chahiye (custom_domain_email.md dekho). Yahan sirf record banta hai taaki
    Boss ko dikhe ke is member ki email setup pending hai; SMTP/IMAP + password
    Boss Email Account me alag se bharega. Koi password yahan invent/store nahi hota.
    """
    if frappe.db.exists("Email Account", {"email_id": member.email}):
        return frappe.db.get_value("Email Account", {"email_id": member.email}, "name")
    acc = frappe.new_doc("Email Account")
    acc.email_id = member.email
    acc.email_account_name = "{0} ({1})".format(member.full_name, member.job_profile)
    # SMTP/IMAP bina domain ke mail-host ke nahi bhar sakte — PENDING: Boss live setup me bharega.
    acc.enable_incoming = 0
    acc.enable_outgoing = 0
    acc.insert(ignore_permissions=True)
    return acc.name


@frappe.whitelist()
def onboard_team_member(docname, initial_password):
    """Boss-only. Team Member ko ek flow me live karo. Returns summary (password kabhi nahi)."""
    _require_admin()
    if not initial_password or len(initial_password) < 8:
        frappe.throw(_("Initial password kam se kam 8 characters ka hona chahiye."))
    member = frappe.get_doc("Team Member", docname)
    if member.onboarding_status == "Completed":
        frappe.throw(_("Ye member pehle se onboarded hai."))
    member.validate()
    user = _create_user(member, initial_password)
    reg = _create_registry_entry(member)
    acc = _create_email_account_record(member)
    member.linked_user = user
    member.whatsapp_registry_entry = reg
    member.email_account = acc
    member.onboarding_status = "Completed"
    member.status = "Active"
    member.onboarded_by = frappe.session.user
    member.onboarded_on = frappe.utils.today()
    member.save(ignore_permissions=True)
    _audit("ONBOARDED", member.name, "role={0}".format(JOB_PROFILE_TO_ROLE[member.job_profile]))
    return {
        "member": member.name,
        "user": user,
        "role": JOB_PROFILE_TO_ROLE[member.job_profile],
        "whatsapp_registry": reg,
        "email_account": acc,
        "status": "Completed",
    }


@frappe.whitelist()
def disable_team_member(docname):
    """Boss-only. Disable ek saath teeno jagah: Team Member + User login + WhatsApp Registry."""
    _require_admin()
    member = frappe.get_doc("Team Member", docname)
    member.status = "Inactive"
    member.onboarding_status = "Disabled"
    member.save(ignore_permissions=True)
    if member.linked_user and frappe.db.exists("User", member.linked_user):
        frappe.db.set_value("User", member.linked_user, "enabled", 0)
    if member.whatsapp_registry_entry and frappe.db.exists(
            "WhatsApp Registry", member.whatsapp_registry_entry):
        frappe.db.set_value("WhatsApp Registry", member.whatsapp_registry_entry, "status", "Inactive")
    _audit("DISABLED", member.name, "user+registry bhi Inactive")
    return {"member": member.name, "status": "Disabled"}


@frappe.whitelist()
def reset_team_member_password(docname, new_password):
    """Boss-only. Sirf User ka password badalta hai. Password kabhi log/file/WhatsApp me nahi jata."""
    _require_admin()
    if not new_password or len(new_password) < 8:
        frappe.throw(_("Naya password kam se kam 8 characters ka hona chahiye."))
    member = frappe.get_doc("Team Member", docname)
    if not member.linked_user:
        frappe.throw(_("Is member ka ERPNext User abhi bana hi nahi — pehle Onboard karo."))
    user = frappe.get_doc("User", member.linked_user)
    user.new_password = new_password
    user.save(ignore_permissions=True)
    _audit("PASSWORD RESET", member.name)
    return {"member": member.name, "status": "Password reset (value kahin save nahi hui)"}


@frappe.whitelist()
def remove_team_member(docname):
    """Boss-only. Soft-remove: Disable karo + Removed mark karo. Hard delete nahi — audit ke liye
    record rehta hai (INSTALL.md: 'delete mat karo, audit ke liye')."""
    _require_admin()
    disable_team_member(docname)
    member = frappe.get_doc("Team Member", docname)
    member.onboarding_status = "Removed"
    member.save(ignore_permissions=True)
    _audit("REMOVED (soft)", member.name)
    return {"member": member.name, "status": "Removed (record audit ke liye rakha hai)"}


@frappe.whitelist()
def get_team_list():
    """Team Onboarding page ki list. Boss-only page se call hota hai."""
    _require_admin()
    return frappe.get_all("Team Member",
                          fields=["name", "full_name", "job_profile", "karigar_skill",
                                  "department", "joining_date", "status",
                                  "whatsapp_number", "email", "onboarding_status"],
                          order_by="full_name asc")
