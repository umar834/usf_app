# Copyright (c) 2026, MicroMerger Pvt Ltd and contributors
# License: MIT

import frappe

from usf_app.hr.setup_config import HR_SETUP_SECTIONS


def is_item_configured(item: dict) -> bool:
	link_type = item.get("link_type")
	link_to = item.get("link_to")

	if not link_to or not frappe.db.exists("DocType", link_to):
		return True

	if item.get("is_single") or link_type == "DocType" and frappe.get_meta(link_to).issingle:
		return _is_single_configured(link_to, item.get("check_fields") or [])

	if link_type == "DocType":
		return frappe.db.count(link_to) > 0

	return True


def _is_single_configured(doctype: str, fields: list) -> bool:
	if not fields:
		return True

	meta = frappe.get_meta(doctype)
	for field in fields:
		if field not in meta.get_valid_columns():
			continue
		if frappe.db.get_single_value(doctype, field):
			return True

	return False


def get_setup_status() -> list[dict]:
	"""Return setup completion status for sidebar highlighting."""
	status = []

	for section in HR_SETUP_SECTIONS:
		for item in section["items"]:
			complete = is_item_configured(item)
			status.append(
				{
					"label": item["label"],
					"link_to": item.get("link_to"),
					"link_type": item.get("link_type"),
					"section": section["title"],
					"complete": complete,
				}
			)

	return status


def get_pending_labels() -> list[str]:
	return [row["label"] for row in get_setup_status() if not row["complete"]]
