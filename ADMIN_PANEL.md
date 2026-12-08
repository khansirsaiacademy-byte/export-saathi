# Team Onboarding — Admin Panel (Administrator / Boss Only)

**Status: SCAFFOLD ONLY — bench par install/test karna baki hai. Live nahi hai.**
User requirement (2026-12-08): "admin panel chahiye jaha me team ka naam unki job profile
function dunga uske baad details fill hote hi shuru. Domain: exportsathi.khansirai.cloud"

**Admin Panel ka login Administrator account se hoga** (user ne 2026-12-08 confirm kiya):
ERPNext ka **Administrator** (username `Administrator`, System Manager) hi Admin Panel ka
owner hai. Administrator ka password Coolify `SERVICE_PASSWORD_ADMIN` me hai — uski value
kahin nahi likhi jayegi, invent nahi ki jayegi.

## 1. Panel kahan hai

- Frappe Desk page: **Team Onboarding** (`export_saathi/page/team_onboarding/`)
  - Route: Desk → Team Onboarding (app install ke baad)
  - **Sirf Administrator ya Boss khol sakta hai.** Page khulte hi do jagah check hota hai:
    `team_onboarding.py` (server) + `team_onboarding.js` (client) — Administrator/Boss nahi hai to
    "sirf Administrator ya Boss khol sakta hai" dikhega, list bhi nahi milegi.

### Administrator vs Boss — farq saaf-saaf

| | Administrator | Boss |
|---|---|---|
| Kaun hai | ERPNext ka system owner — username `Administrator`, System Manager role | Business owner — apna user, role `ExportSaathi Boss` (jaise Danish) |
| Login | Username `Administrator`, password Coolify `SERVICE_PASSWORD_ADMIN` se (value kahin nahi likhi jati) | Apni email + apna password |
| Admin Panel | Khol sakta hai, team add kar sakta hai, role de sakta hai, password set/reset kar sakta hai, user disable kar sakta hai | Khol sakta hai, team add kar sakta hai, role de sakta hai, password set/reset kar sakta hai, user disable kar sakta hai |
| Baaki kaam | System setting, app install, backup — sab | Business control — orders, payment, costing — sab (setting/app install nahi) |

**Matlab:** Admin Panel ka control Administrator ke paas rahega, aur Boss ka apna user bhi
hoga lekin Admin Panel usi ko khulega jo Administrator ya Boss hai — Manager, Merchandiser,
Accountant, Sales, Godown, Karigar me se koi nahi khol payega.
- Data DocType: **Team Member** (`export_saathi/doctype/team_member/`)
  - DocType permissions: Boss = full (read/write/create/delete), Manager = read-only,
    baaki roles = no access. User banana/setting waise bhi sirf Boss ka kaam hai (blueprint p10).

## 2. Add Team Member — form fields

| Field | Type / Rule |
|---|---|
| Full Name | Data, zaroori |
| Job Profile / Function | Dropdown, zaroori: Boss, Manager, Merchandiser, Accountant, Sales, Godown, Karigar |
| Karigar Skill | Dropdown — sirf Karigar ho to dikhega + zaroori: Casting, Engraving, Polishing, Plating, Lacquer, QC, Packing |
| Department | Data — jaise Production / Sales / Accounts / Godown |
| Joining Date | Date |
| WhatsApp Number | Data, zaroori — 91-prefixed, 12 digits (jaise 91XXXXXXXXXX). Galat format ya duplicate number par save nahi hoga. 10-digit number par 91 guess karke nahi lagaya jata. |
| Email (Custom Domain) | Email, zaroori — sirf custom-domain, jaise `name@<exporter-domain>`. Gmail / Outlook / Yahoo / Rediff block hai (`validate_custom_domain_email`). Yehi email ERPNext User ki login id banegi. |
| Status | Active / Inactive (default Active) |
| Onboarding Status | Pending / Completed / Disabled / Removed — auto-set, Boss haath se nahi badalta |

**Password form me nahi hai.** Initial password Boss "Onboard" dabane par ek dialog me bharte hain
(kam se kam 8 characters). Wo value seedha ERPNext User par jati hai, Team Member doc me
kabhi save nahi hoti, log/file/WhatsApp me kabhi nahi likhi jati.

## 3. Onboarding flow — details fill hote hi shuru

Boss form bharta hai → Save → Team Member banta hai, **Onboarding Status = Pending**.
Phir Boss list me **Onboard** dabata hai (password dialog) → ek flow me ye sab banta hai:

0. **Pehle Administrator login karega** — `exportsathi.khansirai.cloud` (ya `erp.khansirai.cloud`)
   kholo, username `Administrator`, password Coolify `SERVICE_PASSWORD_ADMIN` se.
   Login ke baad hi Team Onboarding page khulega. (Boss apne user se bhi khol sakta hai —
   upar Administrator vs Boss table dekho.)
1. **ERPNext User** — email = login id, alag password (hash hoke store), Role = Job Profile se:
2. **WhatsApp Registry entry** — naam + number + role, Status Active, Linked User + Registered By/On set.
3. **Email Account record** — `name@<exporter-domain>` ka placeholder/record banta hai.
   Frappe mailbox nahi banata — mailbox domain ke mail-host par pehle se hona chahiye.
   SMTP/IMAP + mailbox password Boss Email Account me alag se bharega (custom_domain_email.md).
4. **Audit log entry** — kisne onboard kiya, kab, kaun sa role (password kabhi log nahi hota).
5. Team Member update — Linked User + Registry + Email Account link, Onboarding Status = **Completed**,
   Onboarded By/On set. **Uske baad member shuru** — apne login se panel khol sakta hai,
   aur registered number se WhatsApp par kaam kar sakta hai (apne role ke hisab se).

### Job Profile → Role mapping

| Job Profile (form) | ERPNext Role | WhatsApp Registry Role |
|---|---|---|
| Boss | ExportSaathi Boss | Boss |
| Manager | ExportSaathi Manager | Manager |
| Merchandiser | ExportSaathi Merchandiser | Merchandiser |
| Accountant | ExportSaathi Accountant | Accountant |
| Sales | ExportSaathi Sales | Sales |
| Godown | ExportSaathi Godown | Godown |
| Karigar | ExportSaathi Godown (web login) | Karigar |

Karigar ka web login Godown role se hota hai, lekin usko User Permission se sirf apna
Karigar Job Work dikhega (live setup me Boss lagayega). Registry me uska Role "Karigar" rehta hai,
taaki n8n usko karigar wale hi kaam de.

Permissions `fixtures/role_permissions.md` me hain — Merchandiser: Buyer/Order/Sample/Catalog/Email
(draft); **NO** approval, payment-final, price-change, delete, user/setting.

## 4. Team List — actions

List me har member ke saath ye actions hain (sab Boss-only, server par bhi Boss check hai):

| Action | Kya hota hai |
|---|---|
| **Onboard** | Upar §3 ka flow. Pehle se Completed ho to rok lagegi. |
| **Edit** | Team Member form khulta hai — naam, profile, number, email, department badlo. Number/email badalne par dobara validation + duplicate check chalega. |
| **Disable** | **Teeno ek saath band:** Team Member Status Inactive + Onboarding Status Disabled + ERPNext User `enabled = 0` + WhatsApp Registry Status Inactive. Member usi waqt se login bhi nahi kar payega, WhatsApp se bhi kuch nahi kar payega. |
| **Reset Password** | Sirf User ka password badalta hai (dialog me naya password). Password kahin save/log nahi hota, WhatsApp par nahi bheja jata. Boss ko member ko password surakshit tareeke se dena hai; first login par change karne ko kaho. |
| **Remove** | **Soft-remove:** Disable (§ upar) + Onboarding Status = Removed. Hard delete **nahi** hota — audit ke liye record rehta hai (INSTALL.md me bhi yahi rule hai: "delete mat karo"). |

## 5. Kya NOT hai (security)

- Koi shared/common password nahi — har member ka alag User + alag password.
- Password kabhi plain text me WhatsApp/email/file/log me nahi jata.
- WhatsApp se User banana / password reset / payment-final / price-change / delete kabhi nahi hoga.
- Bina registration ke number se kuch nahi hoga — Registry check n8n + server dono par hai.
- Team member ke naam/number/email/password invent nahi kiye gaye — sab PENDING USER hai
  (phase1-progress.md §7 dekho).

## 6. Files

- `export_saathi/doctype/team_member/team_member.json` + `team_member.py` (validate + onboard/disable/reset/remove/get_team_list)
- `export_saathi/page/team_onboarding/team_onboarding.json` + `.py` + `.js` (Boss-only page + list + actions)
- `export_saathi/fixtures/role_permissions.md` (matrix + mapping), `hooks.py` (Team Member fixtures + audit hook)
- Domain plan alag file me hai: `DOMAIN.md` (exportsathi.khansirai.cloud)
