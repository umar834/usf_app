# Copyright (c) 2026, MicroMerger Pvt Ltd and contributors
# License: MIT

import json
import uuid

import frappe

from usf_app.hr.setup_config import HR_SETUP_SECTIONS, HR_SETUP_SIDEBAR, HR_SETUP_WORKSPACE


def sync_hr_setup_workspace():
	"""Rebuild HR Setup workspace + sidebar with all HR prerequisites."""
	if "hrms" not in frappe.get_installed_apps():
		return

	_sync_workspace()
	_sync_workspace_sidebar()
	_clear_caches()


def _sync_workspace():
	if not frappe.db.exists("Workspace", HR_SETUP_WORKSPACE):
		return

	doc = frappe.get_doc("Workspace", HR_SETUP_WORKSPACE)
	doc.links = []

	for section in HR_SETUP_SECTIONS:
		doc.append(
			"links",
			{
				"type": "Card Break",
				"label": section["title"],
				"link_count": len(section["items"]),
				"hidden": 0,
				"onboard": 0,
				"is_query_report": 0,
			},
		)
		for item in section["items"]:
			doc.append(
				"links",
				{
					"type": "Link",
					"label": item["label"],
					"link_to": item["link_to"],
					"link_type": item["link_type"],
					"hidden": 0,
					"onboard": 0,
					"is_query_report": 0,
				},
			)

	doc.content = _build_workspace_content()
	doc.title = HR_SETUP_WORKSPACE
	doc.public = 1
	doc.is_hidden = 0
	doc.icon = "hr"
	doc.flags.ignore_links = True
	doc.save(ignore_permissions=True)


def _build_workspace_content() -> str:
	blocks = [
		{
			"id": _uid(),
			"type": "header",
			"data": {
				"text": (
					'<span class="h4"><b>HR prerequisites</b></span>'
					'<p class="text-muted mt-2 mb-0">Configure these masters before HR goes live. '
					"Pending items are highlighted in orange in the sidebar.</p>"
				),
				"col": 12,
			},
		},
	]

	for section in HR_SETUP_SECTIONS:
		blocks.append(
			{
				"id": _uid(),
				"type": "card",
				"data": {"card_name": section["title"], "col": 4},
			}
		)

	return json.dumps(blocks)


def _sync_workspace_sidebar():
	if not frappe.db.exists("Workspace Sidebar", HR_SETUP_SIDEBAR):
		return

	doc = frappe.get_doc("Workspace Sidebar", HR_SETUP_SIDEBAR)
	doc.items = []

	doc.append(
		"items",
		{
			"type": "Link",
			"label": "Home",
			"link_type": "Workspace",
			"link_to": HR_SETUP_WORKSPACE,
			"icon": "home",
			"child": 0,
			"indent": 0,
			"collapsible": 1,
			"keep_closed": 0,
			"show_arrow": 0,
		},
	)

	for section in HR_SETUP_SECTIONS:
		doc.append(
			"items",
			{
				"type": "Section Break",
				"label": section["title"],
				"icon": section.get("icon") or "database",
				"child": 0,
				"indent": 1,
				"collapsible": 1,
				"keep_closed": 0,
				"show_arrow": 0,
			},
		)
		for item in section["items"]:
			row = {
				"type": "Link",
				"label": item["label"],
				"link_type": item["link_type"],
				"link_to": item["link_to"],
				"child": 1,
				"indent": 0,
				"collapsible": 1,
				"keep_closed": 0,
				"show_arrow": 0,
			}
			if item.get("navigate_to_tab"):
				row["navigate_to_tab"] = item["navigate_to_tab"]
			if item.get("url"):
				row["url"] = item["url"]
				row["link_type"] = "URL"
			doc.append("items", row)

	doc.title = HR_SETUP_WORKSPACE
	doc.header_icon = "hr"
	doc.module = "HR"
	doc.flags.ignore_links = True
	doc.save(ignore_permissions=True)


def _uid() -> str:
	return uuid.uuid4().hex[:10]


def _clear_caches():
	frappe.clear_cache(doctype="Workspace")
	frappe.clear_cache(doctype="Workspace Sidebar")
	frappe.cache.delete_key("bootinfo")
