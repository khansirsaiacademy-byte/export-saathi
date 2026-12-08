# ExportSaathi — Custom Frappe App (Phase 1 scaffold)

Moradabad exporters ke liye ERPNext v15 custom app. Blueprint:
`workspace/goals/exportsaathi-erp-system/files/exportsaathi-blueprint/exportsaathi-blueprint.pdf` (v1, Dec 2026).

**Status: SCAFFOLD ONLY — NOT installed, NOT tested on a live bench.**
- Live ERPNext core v15 at https://erp.khansirai.cloud is core-only (Frappe 15.129 / ERPNext 15.128).
- Is app ko bench par install karke test karna baki hai. Live install ka plan `INSTALL.md` me hai;
  Coolify dashboard sirf user ke apne PC/Chrome se reachable hai, isliye live install usi session me hoga.
- AI features (photo entry, bulk SEO, natural-language reports) **draft-only** hain — koi AI entry
  bina manager YES ke final nahi hoti. Natural-language reports direct SQL nahi chalati,
  sirf safe Frappe API calls use karti hain.
- WhatsApp: sirf registered number. Payment final / price change / delete WhatsApp se BLOCKED.

## Phase 1 scope (blueprint p12)
- Module A Karigar/Job-Work, B Costing basic (manual metal rate), C Export Documents + CBM,
  D Buyer Orders, F Catalog + PDF + Bulk Edit (basic), I WhatsApp registered-number entry + approval
- Security full: alag user/password per role (Boss/Manager/Merchandiser/Accountant/Sales/Godown),
  Role/Permission matrix, WhatsApp Registry
  ERPNext ke andar, Draft -> Manager YES/NO, audit log, Boss dashboard basic + alerts
- Merchandiser role (2026-12-08 add-on): buyer baat, sample follow-up, order tracking,
  production coordination, costing/quotation DRAFT — payment final / price change / delete / user-setting nahi
- Custom-domain email (Module G add-on): har user ki apni domain id (SMTP/IMAP, Frappe Email Account),
  har role ki apni signature — Gmail/Outlook id se system mail nahi (detail: export_saathi/email/custom_domain_email.md)
- AI har module me draft-only (ai/ai_per_module.md): Email reply, photo entry, bulk SEO, NL report
  (safe Frappe API, direct SQL nahi), PO PDF draft, WhatsApp voice/text entry, costing suggestion,
  follow-up draft — koi AI entry bina human YES ke final nahi

## Layout
- `export_saathi/hooks.py` — app metadata, fixtures, DocType JS/CSS, scheduled alerts
- `export_saathi/doctype/<name>/<name>.json` + `<name>.py` — DocTypes + server logic
- `export_saathi/doctype/team_member/` — Team Member DocType (Admin Panel ka data)
- `export_saathi/page/team_onboarding/` — Team Onboarding Admin Panel (Desk page, Administrator/Boss only)
- `ADMIN_PANEL.md` — Team Onboarding flow (Administrator login → form → onboard → shuru)
- `DOMAIN.md` — exportsathi.khansirai.cloud domain plan (DNS + Coolify + SSL)
- `export_saathi/fixtures/` — roles, custom DocType permissions, print-format fixtures
- `export_saathi/print_formats/` — Proforma/Commercial Invoice, Packing List, Catalog PDF (Jinja)
- `export_saathi/utils/` — cbm.py, costing.py, security.py (registry check), audit.py
- `export_saathi/dashboard/` — Boss dashboard queries (read-only, safe API)
- `tests/` — smoke tests (bench par chalane ke liye; abhi NOT RUN)

## Admin Panel — Team Onboarding (Administrator / Boss only)

- Desk page **Team Onboarding**: Administrator login karke (username `Administrator`,
  password Coolify `SERVICE_PASSWORD_ADMIN` se — value kahin nahi likhi jati) ya Boss apne
  user se khol sakta hai. Baaki koi role nahi khol sakta.
- Boss/Administrator team ka naam + job profile/function bharta hai → Onboard dabate hi
  ERPNext User (alag password) + Role + WhatsApp Registry entry + custom-domain Email Account
  record ek flow me ban jate hain, phir member shuru. Detail: `ADMIN_PANEL.md` dekho.
- Domain: `exportsathi.khansirai.cloud` (plan `DOMAIN.md` me — abhi live nahi hai).

## Install (summary — detail INSTALL.md me)
```bash
bench get-app export_saathi <git-url>   # repo banne ke baad; abhi local path se
bench --site erp.khansirai.cloud install-app export_saathi
bench --site erp.khansirai.cloud migrate
```
