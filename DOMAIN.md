# Domain Plan — exportsathi.khansirai.cloud

**Status: PLAN ONLY. Domain live nahi hai, DNS record aur Coolify step baki hai.**

## 0. Aaj ki check (2026-12-08, is task me ki gayi)

- `curl https://exportsathi.khansirai.cloud/` → **failed, HTTP 000 — domain abhi nahi khulta.**
- Is VM ke DNS me `exportsathi.khansirai.cloud` → `198.18.135.224` dikha, lekin
  `erp.khansirai.cloud` → `198.18.135.225` aur `khansirai.cloud` → `198.18.135.226` bhi
  usi `198.18.135.x` range me dikhe. `198.18.0.0/15` benchmarking (CGNAT) range hai —
  ye kisi VPS ka asli public IP nahi hai. Isliye is check se **koi A-record target nikaal kar
  mat lagao** — asli VPS IP Coolify session me confirm karna hai (neeche §2 dekho).
- `erp.khansirai.cloud` isi check me HTTP 200 deta hai — ERPNext core live hai, usi site par
  ye domain jodna hai (recommendation §3 dekho).

## 1. Kya chahiye — DNS A record

| Record | Naam | Type | Value |
|---|---|---|---|
| A | `exportsathi` | A | **VPS ka asli public IP — Coolify me confirm karke bharo, guess mat karo** |

- Ye record `khansirai.cloud` ke DNS me lagega — jahan bhi wo domain manage hota hai
  (registrar / Cloudflare — is task me confirm nahi hua, PENDING USER).
- TTL kam rakho (jaise 300) pehle, taaki galti ho to jaldi badal sako.
- Record lagne ke baad propagation ka wait karo (kuch minute se kuch ghante),
  phir `https://exportsathi.khansirai.cloud/` kholo — tab bhi Coolify me domain add
  kiye bina HTTPS nahi chalega (§2).

## 2. Coolify steps (user ke PC/Chrome se — cloud browser se nahi khulta)

1. User apne Chrome se Coolify khole → project **`erpnext-test`** → ERPNext resource
   (wahi resource jis par `erp.khansirai.cloud` chal raha hai).
2. **VPS IP confirm karo:** Coolify me server/resource par dikh raha public IP note karo —
   yahi IP §1 ke A record me lagega. VM DNS check wala `198.18.135.224` yahan mat likho.
3. Resource → **Domains** → domain add karo: `exportsathi.khansirai.cloud`
   (Traefik label / domain field — Coolify UI ke hisab se; purana `erp.khansirai.cloud`
   domain wahi rehne do, hatao mat).
4. **SSL:** Traefik + LetsEncrypt se auto-SSL milega — domain add karke redeploy karo,
   phir `https://exportsathi.khansirai.cloud/` kholo aur lock icon check karo.
   **Admin Panel login yahi se hoga:** username `Administrator`, password Coolify
   `SERVICE_PASSWORD_ADMIN` se (value kahin nahi likhi jati) — login ke baad Desk → Team Onboarding.
5. Redeploy ke baad verify karo: login page khule, `Help > About` me wahi site/apps dikhe,
   aur Team Onboarding page (Administrator login se) khule.
6. Koi error aaye to aage mat badho — error text save karo, domain hatao mat.

## 3. Same site par extra domain, ya alag site? — Recommendation

**Recommendation: `exportsathi.khansirai.cloud` ko existing site `erp.khansirai.cloud` par
additional domain banao. Alag site mat banao.**

Kyun (Phase 1 ke liye):
- Ek hi bench/site, ek hi database, ek hi login — Team Onboarding, Karigar, Buyer Order,
  Catalog, WhatsApp Registry sab ek hi data par chalenge. Alag site hoti to do database,
  do login, data sync ka alag kaam hota.
- Koi extra install/migrate nahi — sirf Coolify me domain add + redeploy.
- SSL free (Traefik/LetsEncrypt), kharcha wahi VPS ka jo pehle se hai.
- Admin Panel ka URL hi badal jayega: Boss `exportsathi.khansirai.cloud` kholega,
  `erp.khansirai.cloud` bhi chalta rahega (dono ek hi site par point karenge).

Alag site kab chahiye hota (abhi nahi):
- Phase 3 multi-client white-label me — har exporter ka apna alag site/database/branding ho,
  to alag site banti hai. Phase 1 pilot me ek exporter, ek site hi sahi hai.

**Decision abhi bhi user ke liye khula hai** — agar wo alag site chahta hai to §2 ke steps
badal jayenge (naya site + naya install + data copy). Default plan upar wala hai.

## 4. Is domain se kya-kya chalega

- Admin Panel / Team Onboarding: `https://exportsathi.khansirai.cloud/` → Desk → Team Onboarding.
  Login: Administrator (username `Administrator`, password Coolify `SERVICE_PASSWORD_ADMIN` se —
  value kahin nahi likhi jati) ya Boss apne user se. Baaki koi role panel nahi khol sakta.
  Administrator = system owner, Boss = business owner (ADMIN_PANEL.md me farq likha hai).
- Poora ERPNext + ExportSaathi app — yahi panel domain hoga, `erp.khansirai.cloud` backup URL rahega.
- **Ye domain email domain nahi hai.** Exporter ki custom email (`name@<exporter-domain>`)
  pilot exporter ke apne domain se hogi (custom_domain_email.md dekho) — uska is domain se
  koi lena-dena nahi hai.

## 5. PENDING USER — live karne ke liye chahiye

- [ ] `khansirai.cloud` ka DNS kahan manage hota hai (registrar / Cloudflare account) — A record wahi lagega
- [ ] VPS ka asli public IP (Coolify session me confirm hoga)
- [ ] User ke Chrome se Coolify control (domain add + redeploy ke liye)
- [ ] Decision: additional domain (recommended) ya alag site — confirm karo
- [ ] Pilot exporter ka apna custom email domain (alag cheez — §4 dekho)
