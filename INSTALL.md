# ExportSaathi Phase 1 — LIVE INSTALL PLAN (erp.khansirai.cloud)

**Status: PLAN ONLY. Live install NOT done, NOT tested.**
**Blocker:** Coolify dashboard sirf user ke apne PC/Chrome se reachable hai (cloud browser se nahi).
Live install usi Chrome session me hoga jahan Coolify login hai. Is plan ke bina koi live change mat karo.

## 0. Pre-checks (user ke Chrome / Coolify session me)
1. Coolify kholo -> project `erpnext-test` -> resource ERPNext (Frappe/ERPNext v15) -> Terminal/Console.
2. Confirm karo: `bench --version`, `bench list-apps`, site name (expected `erp.khansirai.cloud`).
   Agar site name alag ho to commands me wahi site name use karo — guess mat karo.
3. Backup lo (Coolify terminal me, bench user se):
   ```bash
   bench --site <site> backup --with-files
   ```
   Backup file ka path note karo. Backup ke bina migrate mat karo.
4. Company setup check: ERPNext me Company, GSTIN, address, bank, currency (INR base, USD/EUR/GBP
   price lists) pehle se hai ya nahi — nahi hai to pehle Company Setup Wizard poora karo.

## 1. Apps install karne hain — v15 branches (exact, verify karna)
Sab apps `version-15` branch par hain, EXIM ko chhod kar (neeche note dekho).
Har `get-app` se pehle GitHub par branch exist karta hai ya nahi, Coolify terminal se check karo.

| App | Repo | Branch | Bench command (Coolify terminal) |
|---|---|---|---|
| Frappe CRM | https://github.com/frappe/crm | version-15 | `bench get-app crm --branch version-15 https://github.com/frappe/crm` |
| Frappe HRMS | https://github.com/frappe/hrms | version-15 | `bench get-app hrms --branch version-15 https://github.com/frappe/hrms` |
| India Compliance | https://github.com/resilient-tech/india-compliance | version-15 | `bench get-app india_compliance --branch version-15 https://github.com/resilient-tech/india-compliance` |
| EXIM (Finbyz) | https://github.com/finbyz/exim | **VERIFY FIRST** — repo me v15-compatible branch/tag check karo (`version-15` / `main`); galat branch install mat karo | `bench get-app exim --branch <verified-branch> https://github.com/finbyz/exim` |
| ExportSaathi (custom) | GitHub repo **abhi banana baki hai** — is scaffold ko pehle repo me push karo, phir URL yahan likho | main | `bench get-app export_saathi <repo-url>` |

> Note: Frappe CRM ka app name `crm` hai, HRMS ka `hrms`, India Compliance ka `india_compliance`,
> EXIM ka `exim`. Agar kisi app ka v15 branch na mile to install roko aur parent agent ko batao —
> force-install / wrong-branch install mat karo.

## 2. Install order (ek-ek karke, har step par migrate + verify)
```bash
cd <bench-path>   # Coolify container ke andar bench directory (Coolify terminal me `pwd` se confirm karo)
bench get-app crm --branch version-15 https://github.com/frappe/crm
bench get-app hrms --branch version-15 https://github.com/frappe/hrms
bench get-app india_compliance --branch version-15 https://github.com/resilient-tech/india-compliance
bench get-app exim --branch <verified-branch> https://github.com/finbyz/exim
bench get-app export_saathi <repo-url>
bench --site <site> install-app crm
bench --site <site> install-app hrms
bench --site <site> install-app india_compliance
bench --site <site> install-app exim
bench --site <site> install-app export_saathi
bench --site <site> migrate
bench --site <site> clear-cache
bench restart
```
Har `install-app` ke baad: site kholo, App list me app dikhe, aur `Help > About` me version check karo.
Koi error aaye to aage mat badho — error text save karo.

## 3. Post-install setup (web panel, admin se)
1. Roles banao (fixtures se auto aayenge, phir bhi verify karo): ExportSaathi Boss / Manager /
   Accountant / Sales / Godown. Har role ko blueprint p10 matrix ke hisab se permission mile.
2. Users banao — **Team Onboarding Admin Panel se** (`ADMIN_PANEL.md` dekho): pehle Administrator
   login karega (username `Administrator`, password Coolify `SERVICE_PASSWORD_ADMIN` se — value
   kahin nahi likhi jati), phir team ka naam + job profile/function bharega, Onboard dabate hi
   har bande ka **alag** user + password + role + WhatsApp Registry entry + custom-domain Email
   Account record ek flow me ban jayenge. Boss apne user se bhi panel khol sakta hai.
   Merchandiser ko `ExportSaathi Merchandiser` role milega (fixtures se aayega) — usko Buyer/Order/Sample/
   Catalog/Email (draft) milega, Payment final / Price change / Delete / User-Setting nahi milega.
   Shared password kabhi nahi. Jo user chala jaye usko Admin Panel se Disable karo (User login +
   WhatsApp Registry dono ek saath band honge), delete mat karo (audit ke liye).
3. WhatsApp Registry (DocType `WhatsApp Registry`) me Boss + Manager + Merchandiser ke numbers register karo
   (Role me Merchandiser bhi hai) — naam/number user se lekar hi add karo, invent mat karo.
4. Custom-domain email (`export_saathi/email/custom_domain_email.md` dekho): pilot exporter ka domain +
   har role ki mailbox id (merchandiser@, sales@, accounts@ ...) Frappe Email Account me SMTP/IMAP se
   connect karo; SPF/DKIM/DMARC DNS me lagao; har role ki signature (logo, WhatsApp, catalog link) lagao.
   Domain/mailbox abhi PENDING USER hai — bina domain ke ye step skip karo, Gmail id se substitute mat karo.
5. Metal Rate me pehla rate manual entry karo (brass/copper/zinc + USD/INR) — Phase 1 me auto-feed nahi hai.
6. Company: logo, GSTIN, LUT (agar export under LUT hai to), bank, IEC — pilot exporter se lekar bharo.
7. Test week: draft entries se test karo — WhatsApp entry -> Draft -> Manager YES -> Final.
   Payment/price/delete WhatsApp se test karke confirm karo ke BLOCKED hai.

## 4. Rollback
- Agar migrate fail ho to: `bench --site <site> restore <backup-file>` (backup step 0 se).
- App uninstall (sirf zaroorat pade to): `bench --site <site> uninstall-app <app>` phir migrate.

## 5. Kya is plan me NOT hai
- Live install, live test, koi WhatsApp message bhejna — ye sab user ke Chrome session me hoga.
- Pilot exporter ka data, spare WhatsApp number, pricing final, email ID — ye open decisions hain
  (blueprint p14); bina user ke bataye invent mat karo.
