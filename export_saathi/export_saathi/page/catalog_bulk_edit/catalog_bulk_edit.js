// Catalog Bulk Edit — Boss/Manager-only Desk page (Frappe v15).
// Ek catalog ke saare items ek grid me: photo (upload/change/remove — Item.image),
// naam (Item.item_name), description (Item.description), price (Catalog Item
// price_override; khali = Item ka standard rate), display order — ek Save se sab.
// Delete kabhi nahi hota. Photo upload Dialog + Attach Image control se hota hai.
frappe.pages["catalog-bulk-edit"].on_page_load = function (wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Catalog Bulk Edit"),
		single_column: true,
	});

	if (
		frappe.session.user !== "Administrator" &&
		!frappe.user.has_role("ExportSaathi Boss") &&
		!frappe.user.has_role("ExportSaathi Manager")
	) {
		page.body.html(
			"<div class='alert alert-danger'>" +
			__("Catalog Bulk Edit sirf Administrator, Boss ya Manager khol sakta hai.") +
			"</div>"
		);
		return;
	}

	var state = { catalog: null, meta: null, items: [] };

	page.body.html(
		"<div class='row' style='margin-bottom: 12px;'>" +
			"<div class='col-sm-6'><select id='catalog-picker' class='form-control'>" +
			"<option value=''>" + __("Catalog chuno…") + "</option></select></div>" +
			"<div class='col-sm-6'><button id='catalog-load' class='btn btn-primary'>" +
			__("Load") + "</button> " +
			"<button id='catalog-open' class='btn btn-default' disabled>" +
			__("Open Catalog") + "</button> " +
			"<button id='catalog-print' class='btn btn-default' disabled>" +
			__("Print Preview") + "</button></div>" +
		"</div>" +
		"<div id='catalog-meta' class='text-muted'></div>" +
		"<div id='catalog-grid' style='margin-top: 12px;'>" +
		"<p class='text-muted'>" + __("Pehle upar se ek catalog chuno.") + "</p></div>"
	);

	page.set_primary_action(__("Save All"), save_all);

	page.body.find("#catalog-load").on("click", function () {
		var name = page.body.find("#catalog-picker").val();
		if (name) load_catalog(name);
	});
	page.body.find("#catalog-open").on("click", function () {
		if (state.catalog) frappe.set_route("Form", "Catalog", state.catalog);
	});
	page.body.find("#catalog-print").on("click", function () {
		if (state.catalog) {
			window.open(
				"/app/print/Catalog/" + encodeURIComponent(state.catalog),
				"_blank"
			);
		}
	});

	load_picker();

	function load_picker() {
		frappe.call({
			method: "export_saathi.catalog_bulk_edit.list_catalogs",
			callback: function (r) {
				var sel = page.body.find("#catalog-picker");
				(r.message || []).forEach(function (c) {
					sel.append(
						"<option value='" + esc_attr(c.name) + "'>" +
						esc_html(c.name + " — " + (c.catalog_name || "") +
							" (" + (c.status || "") + ")") +
						"</option>"
					);
				});
				var initial = initial_catalog();
				if (initial) {
					sel.val(initial);
					load_catalog(initial);
				}
			},
		});
	}

	function initial_catalog() {
		// Route options (frappe.set_route("catalog-bulk-edit", {catalog: ...}))
		// ya direct URL ?catalog=CAT-... — dono se auto-load.
		if (frappe.route_options && frappe.route_options.catalog) {
			return frappe.route_options.catalog;
		}
		var q = new URLSearchParams(window.location.search).get("catalog");
		return q || null;
	}

	function load_catalog(name) {
		page.body.find("#catalog-grid").html("<p class='text-muted'>" + __("Loading…") + "</p>");
		frappe.call({
			method: "export_saathi.catalog_bulk_edit.get_catalog_items",
			args: { catalog: name },
			callback: function (r) {
				state.catalog = name;
				state.meta = r.message.catalog;
				state.items = r.message.items || [];
				page.body.find("#catalog-open").prop("disabled", false);
				page.body.find("#catalog-print").prop("disabled", false);
				render_meta();
				render_grid();
			},
		});
	}

	function render_meta() {
		var m = state.meta;
		page.body.find("#catalog-meta").html(
			"<b>" + esc_html(m.catalog_name || m.name) + "</b> — " +
			esc_html(m.name) + " | " + __("Buyer") + ": " + esc_html(m.buyer || "-") +
			" | " + __("Currency") + ": " + esc_html(m.currency || "") +
			" | " + __("Status") + ": " + esc_html(m.status || "") +
			" | " + __("Prices") + ": " + (m.show_prices ? __("Shown") : __("Hidden"))
		);
	}

	function render_grid() {
		if (!state.items.length) {
			page.body.find("#catalog-grid").html(
				"<p class='text-muted'>" + __("Is catalog me abhi koi item nahi hai. Catalog form se Add Row karo.") + "</p>"
			);
			return;
		}
		var html =
			"<table class='table table-bordered'><thead><tr><th style='width:110px;'>" + __("Photo") +
			"</th><th>" + __("Item") + "</th><th>" + __("Name") + "</th><th>" + __("Description") +
			"</th><th style='width:130px;'>" + __("Price") + "</th><th style='width:90px;'>" +
			__("Order") + "</th></tr></thead><tbody>";
		state.items.forEach(function (it, idx) {
			var photo = it.image
				? "<img src='" + esc_attr(it.image) + "' style='width:90px;height:90px;object-fit:cover;display:block;margin-bottom:4px;'>"
				: "<div style='width:90px;height:90px;background:#eee;color:#888;font-size:11px;text-align:center;line-height:90px;margin-bottom:4px;'>" +
					__("No photo") + "</div>";
			html += "<tr data-idx='" + idx + "'><td>" + photo +
				"<button class='btn btn-xs btn-default' data-action='upload'>" + __("Upload") + "</button> " +
				(it.image ? "<button class='btn btn-xs btn-default' data-action='remove-photo'>" + __("Remove") + "</button>" : "") +
				"</td><td><b>" + esc_html(it.item) + "</b></td>" +
				"<td><input type='text' class='form-control input-sm' data-field='item_name' value='" +
					esc_attr(it.item_name) + "'></td>" +
				"<td><textarea class='form-control input-sm' rows='2' data-field='description'>" +
					esc_html(it.description) + "</textarea></td>" +
				"<td><input type='number' min='0' step='0.01' class='form-control input-sm' data-field='price_override' placeholder='" +
					esc_attr(it.standard_rate) + "' value='" +
					(it.price_override === null || it.price_override === undefined ? "" : esc_attr(it.price_override)) +
					"'></td>" +
				"<td><input type='number' min='1' step='1' class='form-control input-sm' data-field='display_order' value='" +
					esc_attr(it.display_order) + "'></td></tr>";
		});
		html += "</tbody></table>";
		html += "<p class='text-muted'>" +
			__("Price khali chhodo to Item ka standard rate lagta hai. Photo badalne se Item ki photo badalti hai — wahi photo Catalog PDF me aati hai. Save dabane se saari rows ek saath save hoti hain; delete yahan se nahi hota.") +
			"</p>";
		page.body.find("#catalog-grid").html(html);

		page.body.find("[data-action='upload']").on("click", function () {
			var idx = $(this).closest("tr").data("idx");
			upload_photo(idx);
		});
		page.body.find("[data-action='remove-photo']").on("click", function () {
			var idx = $(this).closest("tr").data("idx");
			state.items[idx].image = "";
			render_grid();
		});
	}

	function upload_photo(idx) {
		var d = new frappe.ui.Dialog({
			title: __("Upload Photo") + " — " + state.items[idx].item,
			fields: [
				{
					fieldname: "photo",
					fieldtype: "Attach Image",
					label: __("Photo"),
					reqd: 1,
				},
			],
			primary_action_label: __("Use This Photo"),
			primary_action: function (values) {
				d.hide();
				if (values.photo) {
					state.items[idx].image = values.photo;
					render_grid();
				}
			},
		});
		d.show();
	}

	function save_all() {
		if (!state.catalog) {
			frappe.msgprint(__("Pehle ek catalog load karo."));
			return;
		}
		var rows = [];
		page.body.find("#catalog-grid tbody tr").each(function () {
			var idx = $(this).data("idx");
			var it = state.items[idx];
			rows.push({
				row_name: it.row_name,
				item_name: $(this).find("[data-field='item_name']").val(),
				description: $(this).find("[data-field='description']").val(),
				image: it.image || "",
				price_override: $(this).find("[data-field='price_override']").val(),
				display_order: $(this).find("[data-field='display_order']").val(),
			});
		});
		frappe.call({
			method: "export_saathi.catalog_bulk_edit.save_catalog_items",
			args: { catalog: state.catalog, rows: rows },
			freeze: true,
			freeze_message: __("Saving…"),
			callback: function (r) {
				if (r.message) {
					frappe.msgprint(
						__("Saved: ") + r.message.updated_items + " " + __("item(s)") +
						", " + r.message.updated_rows + " " + __("catalog row(s) updated.")
					);
					load_catalog(state.catalog);
				}
			},
		});
	}

	function esc_html(s) {
		return frappe.utils.escape_html(String(s == null ? "" : s));
	}
	function esc_attr(s) {
		return String(s == null ? "" : s)
			.replace(/&/g, "&amp;")
			.replace(/"/g, "&quot;")
			.replace(/</g, "&lt;")
			.replace(/>/g, "&gt;");
	}
};
