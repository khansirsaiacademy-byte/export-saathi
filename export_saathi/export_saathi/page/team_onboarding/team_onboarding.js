// Team Onboarding — Boss-only Admin Panel (Frappe Desk page).
// Scaffold only — bench par test karna baki hai.
// Rules: sirf Administrator (username "Administrator") ya "ExportSaathi Boss" role wala
// ye page khol sakta hai. Administrator = system owner, Boss = business owner.
// Administrator ka password Coolify SERVICE_PASSWORD_ADMIN me hai — value kahin nahi likhi jati.
// Password kabhi list me nahi dikhta, kabhi WhatsApp par nahi bheja jata —
// initial/reset password sirf is dialog me Boss bharte hain, seedha User doc par jata hai.
frappe.pages["team-onboarding"].on_page_load = function (wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Team Onboarding — Admin Panel"),
		single_column: true,
	});

	if (frappe.session.user !== "Administrator" && !frappe.user.has_role("ExportSaathi Boss")) {
		page.body.html(
			"<div class='alert alert-danger'>" +
			__("Team Onboarding Admin Panel sirf Administrator ya Boss khol sakta hai.") +
			"</div>"
		);
		return;
	}

	page.add_inner_button(__("Add Team Member"), function () {
		// Team Member form khulta hai — naam, job profile, WhatsApp, email, department, joining date.
		// Save hote hi status "Pending" rehta hai; "Onboard" dabane par hi User/Registry bante hain.
		frappe.new_doc("Team Member");
	});

	page.add_inner_button(__("Refresh List"), load_list);
	page.body.html("<div id='team-list'>" + __("Loading…") + "</div>");
	load_list();

	function load_list() {
		frappe.call({
			method: "export_saathi.export_saathi.doctype.team_member.team_member.get_team_list",
			callback: function (r) {
				render_list(r.message || []);
			},
		});
	}

	function render_list(members) {
		if (!members.length) {
			page.body.find("#team-list").html(
				"<p class='text-muted'>" +
				__("Abhi koi team member nahi hai. 'Add Team Member' se pehla member bharo.") +
				"</p>"
			);
			return;
		}
		var html = "<table class='table table-bordered'><thead><tr><th>" +
			__("Name") + "</th><th>" + __("Job Profile") + "</th><th>" + __("WhatsApp") +
			"</th><th>" + __("Email") + "</th><th>" + __("Status") +
			"</th><th>" + __("Actions") + "</th></tr></thead><tbody>";
		members.forEach(function (m) {
			var skill = m.karigar_skill ? " (" + m.karigar_skill + ")" : "";
			html += "<tr><td>" + frappe.utils.escape_html(m.full_name) + "</td><td>" +
				frappe.utils.escape_html(m.job_profile + skill) + "</td><td>" +
				frappe.utils.escape_html(m.whatsapp_number) + "</td><td>" +
				frappe.utils.escape_html(m.email) + "</td><td>" +
				frappe.utils.escape_html(m.onboarding_status + " / " + m.status) +
				"</td><td>" +
				"<button class='btn btn-xs btn-primary' data-action='onboard' data-name='" + m.name + "'>" + __("Onboard") + "</button> " +
				"<button class='btn btn-xs btn-default' data-action='edit' data-name='" + m.name + "'>" + __("Edit") + "</button> " +
				"<button class='btn btn-xs btn-warning' data-action='reset' data-name='" + m.name + "'>" + __("Reset Password") + "</button> " +
				"<button class='btn btn-xs btn-danger' data-action='disable' data-name='" + m.name + "'>" + __("Disable") + "</button> " +
				"<button class='btn btn-xs btn-danger' data-action='remove' data-name='" + m.name + "'>" + __("Remove") + "</button>" +
				"</td></tr>";
		});
		html += "</tbody></table>";
		html += "<p class='text-muted'>" +
			__("Disable = Team Member + User login + WhatsApp Registry, teeno ek saath Inactive. Remove = soft-remove, record audit ke liye rehta hai. Password kabhi yahan nahi dikhta.") +
			"</p>";
		page.body.find("#team-list").html(html);

		page.body.find("[data-action]").on("click", function () {
			var action = $(this).data("action");
			var name = $(this).data("name");
			if (action === "edit") {
				frappe.set_route("Form", "Team Member", name);
			} else if (action === "onboard") {
				ask_password(__("Initial Password (kam se kam 8 characters)"), function (pw) {
					call_action("export_saathi.export_saathi.doctype.team_member.team_member.onboard_team_member",
						{ docname: name, initial_password: pw });
				});
			} else if (action === "reset") {
				ask_password(__("Naya Password (kam se kam 8 characters)"), function (pw) {
					call_action("export_saathi.export_saathi.doctype.team_member.team_member.reset_team_member_password",
						{ docname: name, new_password: pw });
				});
			} else if (action === "disable") {
				frappe.confirm(__("Disable karein? User login aur WhatsApp Registry bhi band ho jayenge."), function () {
					call_action("export_saathi.export_saathi.doctype.team_member.team_member.disable_team_member", { docname: name });
				});
			} else if (action === "remove") {
				frappe.confirm(__("Remove karein? Member Disable ho jayega, record audit ke liye rahega."), function () {
					call_action("export_saathi.export_saathi.doctype.team_member.team_member.remove_team_member", { docname: name });
				});
			}
		});
	}

	function ask_password(title, cb) {
		// Password dialog me hi bharo — ye value kahin save nahi hoti, seedha server ko jati hai.
		var d = new frappe.ui.Dialog({
			title: title,
			fields: [{ fieldname: "password", fieldtype: "Password", label: __("Password"), reqd: 1 }],
			primary_action_label: __("Submit"),
			primary_action: function (values) {
				d.hide();
				cb(values.password);
			},
		});
		d.show();
	}

	function call_action(method, args) {
		frappe.call({
			method: method,
			args: args,
			callback: function (r) {
				if (r.message) {
					frappe.msgprint(r.message.status || __("Ho gaya."));
					load_list();
				}
			},
		});
	}
};
