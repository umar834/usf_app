# Copyright (c) 2026, MicroMerger Pvt Ltd and contributors
# License: MIT

from usf_app.brand import set_navbar_logo
from usf_app.hidden_modules import hide_modules_in_database
from usf_app.hr.branding import rename_hrms_app_display
from usf_app.hr.setup import sync_hr_setup_workspace


def after_install():
	set_navbar_logo()
	hide_modules_in_database()
	rename_hrms_app_display()
	sync_hr_setup_workspace()


def after_migrate():
	set_navbar_logo()
	hide_modules_in_database()
	rename_hrms_app_display()
	sync_hr_setup_workspace()
