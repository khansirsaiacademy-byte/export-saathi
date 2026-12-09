# Print Formats
Ye Jinja templates hain. Bench install ke baad ERPNext me **Print Format** DocType me
`Export Document` / `Catalog` ke liye naya format banao aur yahan ka HTML paste karo.
wkhtmltopdf se PDF banega (ERPNext default). Catalog PDF ka final design pilot feedback ke baad.

- `catalog_pdf.html` — COMPLETE template hai: photo + details + price wali catalog.
  Live Desk format "Catalog PDF" (Catalog ka default) me yahi paste karo — purana
  6-line stub nahi. Photo Item.image se aati hai; URL absolute banta hai taaki
  wkhtmltopdf fetch kar sake (site ka host_name https hona chahiye).
- Catalog ki photo/naam/description/price/display-order bulk edit karne ke liye
  Desk page "Catalog Bulk Edit" hai: `export_saathi/export_saathi/page/catalog_bulk_edit/`
  + API `export_saathi/catalog_bulk_edit.py` (Boss/Manager only, no delete).
