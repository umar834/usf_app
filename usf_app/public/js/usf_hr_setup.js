// HR Setup workspace — highlight incomplete prerequisites in orange
(function () {
	const WORKSPACE = "HR Setup";

	function apply_pending_styles(pending_labels) {
		if (!pending_labels?.length) return;

		const pending = new Set(pending_labels);

		pending.forEach((label) => {
			$(`.sidebar-item-container[item-name="${label}"]`).addClass("usf-setup-pending");
		});
	}

	function refresh_hr_setup_status() {
		if (!frappe.boot?.setup_complete) return;

		const on_hr_setup =
			frappe.app?.sidebar?.sidebar_title === WORKSPACE ||
			frappe.get_route_str() === `Workspaces/${WORKSPACE}`;

		if (!on_hr_setup) {
			$(".sidebar-item-container.usf-setup-pending").removeClass("usf-setup-pending");
			return;
		}

		frappe
			.call("usf_app.api.hr_setup.get_hr_setup_status")
			.then((r) => {
				$(".sidebar-item-container.usf-setup-pending").removeClass("usf-setup-pending");
				const pending = (r.message || []).filter((row) => !row.complete).map((row) => row.label);
				apply_pending_styles(pending);
			})
			.catch(() => {});
	}

	frappe.router.on("change", () => {
		setTimeout(refresh_hr_setup_status, 300);
	});

	$(document).on("sidebar_updated", () => {
		setTimeout(refresh_hr_setup_status, 300);
	});

	frappe.ready(() => {
		setTimeout(refresh_hr_setup_status, 1500);
	});
})();
