# Role / Permission Matrix (blueprint p10 + Merchandiser add-on, 2026-12-08)

Fixtures se enforce hoga — bench install ke baad Role Permission Manager se verify karna.

| Kaam | Boss | Manager | Merchandiser | Accountant | Sales | Godown/Karigar |
|---|---|---|---|---|---|---|
| Sab data dekhna | Haan | Apna area | Buyer/Order/Sample/Catalog | Accounts | Buyers | Sirf apna kaam |
| Buyer se baat / follow-up | Haan | Haan | Haan (draft) | Nahi | Haan | Nahi |
| Sample follow-up | Haan | Haan | Haan (draft) | Nahi | Haan | Nahi |
| Order tracking / production coordination | Haan | Haan | Haan (dekhna + draft) | Nahi | Dekhna | Draft only (apna) |
| Costing / Quotation draft banana | Haan | Haan | Haan (draft) | Dekhna | Haan (draft) | Nahi |
| Production / Karigar entry | Haan | Haan | Nahi (sirf dekhna) | Nahi | Nahi | Draft only |
| Entry approve karna | Haan | Haan | Nahi | Nahi | Nahi | Nahi |
| Invoice / Payment | Haan | Nahi | Nahi (dekhna bhi nahi — payment status sirf Boss/Manager/Accountant) | Haan | Nahi | Nahi |
| Quotation / Catalog | Haan | Dekhna | Haan | Nahi | Haan | Nahi |
| Email dekhna / bhejna (draft) | Haan | Haan | Haan (apni custom-domain id se, draft) | Haan (accounts) | Haan | Nahi |
| Price change / Delete | Sirf Boss | Nahi | Nahi | Nahi | Nahi | Nahi |
| Payment final karna | Sirf Boss/Accountant (panel se) | Nahi | Nahi | Haan (panel se) | Nahi | Nahi |
| User banana / Setting | Sirf Boss | Nahi | Nahi | Nahi | Nahi | Nahi |

Notes:
- **Admin Panel (Team Onboarding) ka access:** sirf Administrator (username `Administrator`,
  System Manager — system owner) ya Boss (role `ExportSaathi Boss` — business owner).
  Administrator ka password Coolify `SERVICE_PASSWORD_ADMIN` me hai, value kahin nahi likhi jati.
  Manager / Merchandiser / Accountant / Sales / Godown / Karigar Admin Panel nahi khol sakte.
- **Team Member DocType:** Boss = full, Manager = read-only, baaki roles = no access.
  Team Member banane/onboard/disable/reset/remove ke saare server actions par bhi
  Administrator-ya-Boss check hai (`team_member.py` `_require_admin`).
- **Job Profile → Role mapping (Admin Panel form):** Boss → ExportSaathi Boss,
  Manager → ExportSaathi Manager, Merchandiser → ExportSaathi Merchandiser,
  Accountant → ExportSaathi Accountant, Sales → ExportSaathi Sales,
  Godown → ExportSaathi Godown, Karigar → ExportSaathi Godown (web login; Registry Role = Karigar).
- Merchandiser ka kaam: buyer se baat, sample follow-up, order tracking, production coordination,
  costing/quotation draft. Approval uske haath me nahi — draft Manager/Boss approve karega.
- Delete permission sirf Boss ko hai; WhatsApp se delete kabhi nahi (security.py me block hai).
- Godown/Karigar ko sirf apne Karigar Job Work records dikhenge (permission query / user permission se).
- Har DocType ke `permissions` JSON me ye matrix likhi hai; bench install ke baad
  Role Permission Manager se verify karna.
- Merchandiser ka WhatsApp number bhi WhatsApp Registry me register hoga (Role = Merchandiser);
  bina registration ke WhatsApp se kuch nahi kar payega.
