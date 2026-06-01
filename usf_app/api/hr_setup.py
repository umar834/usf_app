# Copyright (c) 2026, MicroMerger Pvt Ltd and contributors
# License: MIT

import frappe

from usf_app.hr.setup_status import get_setup_status


@frappe.whitelist()
def get_hr_setup_status():
	return get_setup_status()
