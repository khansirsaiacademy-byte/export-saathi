# Custom Domain Email — Module G (add-on, 2026-12-08)

**Rule: Gmail/Outlook ke saath nahi — har exporter/user ka email uske apne custom domain se hoga.**
Jaise `merchandiser@exporter-domain.com`, `sales@exporter-domain.com` — domain pilot exporter
ka hoga, jo abhi user ne nahi diya hai (PENDING USER — invent mat karo).

## Kaise connect hoga (Frappe Email Account, apne domain ke SMTP/IMAP se)

1. **Domain + mailbox pehle se chahiye** — pilot exporter ke paas apna domain + hosting/mailbox
   hona chahiye (jaise cPanel mail, ya Google Workspace / Zoho Mail apne domain par).
   Frappe sirf connect karta hai, mailbox nahi banata.
2. **ERPNext me Email Domain banao** (Setup → Email Domain): domain ka naam, SMTP server/port,
   IMAP server/port, TLS/SSL setting — ye values domain ke mail host se milengi.
3. **Har role ki apni Email Account** (Setup → Email Account, ya User → Email Account):
   - Merchandiser: `merchandiser@<exporter-domain>` — buyer baat + sample follow-up
   - Sales: `sales@<exporter-domain>` — quotation / catalog
   - Accounts: `accounts@<exporter-domain>` — invoice / payment
   - Boss: `info@` ya boss ki id — approval + important mail
   - Har account me **alag SMTP login/password** — password Frappe ke andar hi rahega,
     chat/file me kabhi mat likho.
4. **SPF / DKIM / DMARC** — domain ke DNS me ye teen records lagne chahiye, warna buyer ke
   inbox me mail spam me jayega. Ye kaam pilot ke domain/DNS access wale se hoga;
   Muse DNS change nahi karega.
5. **Inbox ERPNext ke andar** — Gmail kholna band: sab accounts ka inbox Communication list me
   ek jagah dikhega, buyer-wise thread me. Reply kisne kiya, dikhega.
6. **Signature har role ki alag** — `email_signature.html` template dekho: naam, role, logo,
   WhatsApp number, catalog link. Logo pilot exporter ka hoga (PENDING USER).
7. **AI reply draft** — buyer ki mail ka AI draft banega, bhejne se pehle human approve karega
   (ai/ai_per_module.md dekho). Bulk mail sirf opt-in buyers ko, unsubscribe ke saath.

## Kya NOT hai
- Gmail (`@gmail.com`) ya Outlook (`@outlook.com`) id se system mail nahi bheja jayega.
- Koi shared mailbox password nahi — har user ki apni id + apna password.
- Pilot ka domain, mailbox passwords, DNS access — sab PENDING USER hai.
