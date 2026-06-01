# Copyright (c) 2026, MicroMerger Pvt Ltd and contributors
# License: MIT
"""Hide ERPNext / Frappe modules from desk navigation."""

import frappe

# Add module names from Module Def (e.g. "Quality Management") and related desk labels.
HIDDEN_MODULES = [
	{
		"module": "Quality Management",
		"desktop_icon": "Quality",
		"workspace": "Quality",
		"workspace_sidebar": "Quality",
	},
]


def get_hidden_module_names():
	return {entry["module"] for entry in HIDDEN_MODULES if entry.get("module")}


def get_hidden_desktop_icon_labels():
	return {entry["desktop_icon"] for entry in HIDDEN_MODULES if entry.get("desktop_icon")}


def get_hidden_workspace_names():
	names = set()
	for entry in HIDDEN_MODULES:
		if entry.get("workspace"):
			names.add(entry["workspace"])
		if entry.get("workspace_sidebar"):
			names.add(entry["workspace_sidebar"])
	return names


def apply_to_bootinfo(bootinfo):
	"""Remove hidden modules from desk boot payload for every user."""
	hidden_modules = get_hidden_module_names()
	hidden_icons = get_hidden_desktop_icon_labels()
	hidden_workspaces = get_hidden_workspace_names()

	if bootinfo.get("desktop_icons"):
		bootinfo.desktop_icons = [
			icon
			for icon in bootinfo.desktop_icons
			if icon.get("label") not in hidden_icons and not icon.get("hidden")
		]

	if bootinfo.get("workspace_sidebar_item"):
		bootinfo.workspace_sidebar_item = {
			key: sidebar
			for key, sidebar in bootinfo.workspace_sidebar_item.items()
			if sidebar.get("module") not in hidden_modules
			and sidebar.get("label") not in hidden_workspaces
		}

	workspaces = bootinfo.get("workspaces") or {}
	if workspaces.get("pages"):
		workspaces["pages"] = [
			page
			for page in workspaces["pages"]
			if page.get("module") not in hidden_modules and page.get("name") not in hidden_workspaces
		]
		bootinfo.workspaces = workspaces


@frappe.whitelist()
def get_workspace_sidebar_items():
	"""Filter workspace list returned to the desk."""
	from frappe.desk.desktop import get_workspace_sidebar_items as frappe_get_workspace_sidebar_items

	result = frappe_get_workspace_sidebar_items()
	hidden_modules = get_hidden_module_names()
	hidden_workspaces = get_hidden_workspace_names()

	result["pages"] = [
		page
		for page in result.get("pages", [])
		if page.get("module") not in hidden_modules and page.get("name") not in hidden_workspaces
	]
	return result


def hide_modules_in_database():
	"""Persist hides so icons/workspaces stay hidden after cache rebuilds."""
	hidden_modules = get_hidden_module_names()

	for entry in HIDDEN_MODULES:
		icon_label = entry.get("desktop_icon")
		if icon_label and frappe.db.exists("Desktop Icon", icon_label):
			frappe.db.set_value("Desktop Icon", icon_label, "hidden", 1, update_modified=False)

		for workspace_name in {entry.get("workspace"), entry.get("workspace_sidebar")}:
			if workspace_name and frappe.db.exists("Workspace", workspace_name):
				frappe.db.set_value("Workspace", workspace_name, "is_hidden", 1, update_modified=False)

	# Administrator block_modules affects the global module list in desk settings
	for module in hidden_modules:
		_add_blocked_module("Administrator", module)

	_clear_module_caches()


def _add_blocked_module(user: str, module: str):
	user_doc = frappe.get_doc("User", user)
	blocked = {row.module for row in user_doc.get("block_modules") or []}
	if module in blocked:
		return

	user_doc.append("block_modules", {"module": module})
	user_doc.save(ignore_permissions=True)


def _clear_module_caches():
	frappe.clear_cache(doctype="Desktop Icon")
	frappe.clear_cache(doctype="Workspace")
	frappe.cache.delete_key("desktop_icons")
	frappe.cache.delete_key("bootinfo")
