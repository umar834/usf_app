// USF branding — ensure logo displays after desk load
frappe.ready(function () {
	const logo_icon = "/assets/usf_app/images/usf_logo_icon.png";
	const logo_full = "/assets/usf_app/images/usf_logo.png";

	if (frappe.boot) {
		frappe.boot.app_logo_url = logo_icon;
		(frappe.boot.app_data || []).forEach((app) => {
			app.app_logo_url = logo_icon;
		});
	}

	// Navbar (mobile)
	$(".navbar-brand .app-logo").attr("src", logo_icon);

	// Refresh sidebar header icon when it falls back to default app logo
	const patch_sidebar_logo = () => {
		const $header_img = $(".sidebar-header .sidebar-item-icon img");
		if ($header_img.length && $header_img.attr("src")?.includes("frappe-framework")) {
			$header_img.attr("src", logo_icon);
		}
	};

	patch_sidebar_logo();
	$(document).on("sidebar_updated", patch_sidebar_logo);
});
