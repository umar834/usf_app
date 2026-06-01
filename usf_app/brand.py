# Copyright (c) 2026, MicroMerger Pvt Ltd and contributors
# License: MIT

import frappe

USF_LOGO = "/assets/usf_app/images/usf_logo.png"
USF_LOGO_ICON = "/assets/usf_app/images/usf_logo_icon.png"
USF_APP_NAME = "Universal Service Fund"


def boot_session(bootinfo):
	"""Apply USF branding across desk boot data."""
	from usf_app.hidden_modules import apply_to_bootinfo
	from usf_app.hr.branding import apply_hr_branding_to_boot

	bootinfo.app_logo_url = USF_LOGO_ICON

	for app in bootinfo.get("app_data") or []:
		app["app_logo_url"] = USF_LOGO_ICON

	apply_to_bootinfo(bootinfo)
	apply_hr_branding_to_boot(bootinfo)


def update_website_context(context):
	"""Login and public website pages."""
	context["logo"] = USF_LOGO
	context["app_name"] = USF_APP_NAME


def set_navbar_logo():
	"""Persist logo in Navbar / Website settings when not already set."""
	for doctype in ("Navbar Settings", "Website Settings"):
		if frappe.db.exists("DocType", doctype):
			doc = frappe.get_single(doctype)
			if not doc.get("app_logo"):
				frappe.db.set_value(doctype, doctype, "app_logo", USF_LOGO, update_modified=False)

	frappe.clear_cache(doctype="Navbar Settings")
	frappe.clear_cache(doctype="Website Settings")
