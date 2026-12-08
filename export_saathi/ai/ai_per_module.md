# AI Integration — Har Module Mein (draft-only, human approval zaroori)

**Golden rule (sab modules par): koi bhi AI entry bina human YES/approval ke final nahi hogi.
AI draft banata hai, insaan approve karta hai. AI galti kar sakta hai — isliye draft-only.**

Provider (Phase 1): Groq free tier — text Llama 3.3 70B, voice Whisper Large v3 Turbo,
photo Vision model. Limit khatm ho to OpenRouter free / Gemini free par switch ka plan hai,
free hamesha free rahe iski guarantee nahi. n8n AI Agent orchestration karta hai.

| Module | AI kaam | Input | Draft output | Approval gate | Phase |
|---|---|---|---|---|---|
| A Karigar/Job-Work | WhatsApp voice/text se entry draft | Hindi voice/text ("Ramesh ko 50 piece diye") | Karigar Job Work Draft (qty, stage) | Manager YES (WhatsApp/panel) | 1 |
| B Costing | Price suggestion (draft) | Metal rate + purane similar product rate | Costing draft, selling price suggestion | Boss final price tay karega | 1 (basic) / 2 (auto) |
| C Export Documents | Document consistency check (draft) | Invoice/Packing List data | Mismatch alert (qty/weight/CBM) | Accountant/Boss check | 1 (basic) |
| D Buyer Orders | PO PDF/Excel se order draft | Buyer PO PDF upload | Buyer Order Draft (item, qty, price, date) | Manager/Boss approve | 1 (PO import basic) |
| E Sample | Follow-up draft | Sample pending din | Buyer ko follow-up mail/WhatsApp draft | Merchandiser/Boss bhejega | 2 |
| F Catalog | Photo se product entry + Bulk SEO | Maal ki photo / 1000 products | Naam, description, category, tags (draft); English descriptions + SEO titles | Approve ke baad hi save | 1 (photo basic) / 2 (bulk SEO) |
| G Email | AI email reply + Hindi matlab | Buyer ki English email | Hindi ek-line matlab + professional English reply draft | Bhejne se pehle human approve | 2 (Phase 1 me inbox connect only) |
| H AI Layer | Natural-language report | "Pichhle mahine USA ko kitna maal gaya?" | Safe Frappe API query + report (direct SQL NAHI) | Report read-only; koi write nahi | 2 |
| I WhatsApp | Voice/text entry + boss query jawab | WhatsApp message/voice | Draft entry ya record summary (Boss only) | Draft → Manager YES | 1 |
| J Production/QC | Defect hint (trial) | Plating/polish photo | OK/Reject hint | QC final faisla insaan ka | 3 (trial) |
| K Finance | Forex/commission hint | Order currency + rate | Per-order gain/loss estimate | Accountant verify karega | 2 |
| L Leads/Portal | Lead se pehli reply draft | IndiaMART/Alibaba/fair lead | Pehli reply draft | Merchandiser/Boss bhejega | 2/3 |
| M Logistics | Container/CBM estimate | Carton dims + qty | CBM + container fit estimate | Forwarder se verify | 2 |
| O Alerts/Dashboard | Smart alert draft | Stock/delivery/payment data | Alert text (WhatsApp/email draft) | Alert bhejne se pehle rule check | 1 (basic alerts) |

## Implementation — DocType/workflow mein kaise jodega

- Helper: `export_saathi/ai/draft.py` — `create_ai_draft(doctype, data, source)`:
  DocType record `docstatus=0` (Draft) banata hai, `source="AI Draft"` set karta hai,
  aur `ai_confidence` / `ai_note` log karta hai. Ye function **kabhi submit nahi karta**.
- Har AI-made record par `source="AI Draft"` + `approved_by` khaali rehta hai — server-side
  `validate()` (Karigar Job Work) / `security.block_whatsapp_submit` bina approval ke submit rokta hai.
- n8n workflows: AI step ke baad hamesha approval step aata hai (Workflow 13 v2 design dekho).
- Natural-language reports: AI ko sirf whitelist kiye hue safe Frappe API methods call karne
  ki permission hai (`frappe.client.get_list` with filters, dashboard whitelisted methods).
  Direct SQL, `frappe.db.sql` write, delete — AI ke liye bilkul BLOCKED.
- Photo entry: Vision model se draft fields bharte hain; duplicate check pehle (naam/photo match),
  phir human approve karega tabhi Item banega.
- Bulk SEO: 1000 products ek batch me nahi — chhote batches (jaise 50) me draft banta hai,
  approve ke baad hi save hota hai, taaki galti poori list me na faile.

## Phase 1 me AI kya-kya (sach)
- WhatsApp voice/text → Karigar entry draft (Workflow 13 v2 me voice placeholder NOT BUILT hai;
  text pehle, voice Phase 2 me Whisper ke saath).
- Photo se product entry — basic draft (Catalog module).
- Costing price suggestion — draft only.
- PO PDF se order draft — basic (PyMuPDF + OCR).
- Baaki AI (Email reply, Bulk SEO, NL reports, defect trial) Phase 2/3 — Phase 1 me promise nahi.
