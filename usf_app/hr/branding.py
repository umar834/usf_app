# Copyright (c) 2026, MicroMerger Pvt Ltd and contributors
# License: MIT

import frappe

from usf_app.hr.setup_config import HR_APP_DISPLAY_NAME, HR_DESKTOP_ICON_NAME


def apply_hr_branding_to_boot(bootinfo):
	"""Show HR instead of Frappe HR in desk boot data."""
	for app in bootinfo.get("app_data") or []:
		if app.get("app_name") == "hrms":
			app["app_title"] = HR_APP_DISPLAY_NAME

	apps_data = bootinfo.get("apps_data") or {}
	for app in apps_data.get("apps") or []:
		if app.get("name") == "hrms" or app.get("title") == "Frappe HR":
			app["title"] = HR_APP_DISPLAY_NAME


def rename_hrms_app_display():
	"""Persist HR label on desktop icon and child references."""
	if "hrms" not in frappe.get_installed_apps():
		return

	if frappe.db.exists("Desktop Icon", HR_DESKTOP_ICON_NAME):
		frappe.db.set_value(
			"Desktop Icon",
			HR_DESKTOP_ICON_NAME,
			{"label": HR_APP_DISPLAY_NAME},
			update_modified=False,
		)

	# Child workspace icons reference parent_icon by label
	frappe.db.sql(
		"""
		UPDATE `tabDesktop Icon`
		SET parent_icon = %s
		WHERE parent_icon = %s
		""",
		(HR_APP_DISPLAY_NAME, "Frappe HR"),
	)

	frappe.clear_cache(doctype="Desktop Icon")
	frappe.cache.delete_key("desktop_icons")
	frappe.cache.delete_key("bootinfo")
