# Copyright (c) 2026, MicroMerger Pvt Ltd and contributors
# License: MIT
"""Consolidated HR prerequisite / setup items from all HRMS workspace sidebars."""

HR_APP_DISPLAY_NAME = "HR"
HR_DESKTOP_ICON_NAME = "Frappe HR"  # DocType name in ERPNext / HRMS

# Each section mirrors the "Setup" dropdown from an HRMS workspace sidebar.
HR_SETUP_SECTIONS = [
	{
		"title": "Organization",
		"icon": "organization",
		"source_workspace": "HR Setup",
		"items": [
			{"label": "Company", "link_to": "Company", "link_type": "DocType"},
			{"label": "Branch", "link_to": "Branch", "link_type": "DocType"},
			{"label": "Department", "link_to": "Department", "link_type": "DocType"},
			{"label": "Designation", "link_to": "Designation", "link_type": "DocType"},
			{"label": "Employee Group", "link_to": "Employee Group", "link_type": "DocType"},
			{"label": "Employee Grade", "link_to": "Employee Grade", "link_type": "DocType"},
		],
	},
	{
		"title": "Recruitment",
		"icon": "users",
		"source_workspace": "Recruitment",
		"items": [
			{"label": "Interview Type", "link_to": "Interview Type", "link_type": "DocType"},
			{"label": "Job Opening Template", "link_to": "Job Opening Template", "link_type": "DocType"},
			{
				"label": "Appointment Letter Template",
				"link_to": "Appointment Letter Template",
				"link_type": "DocType",
			},
			{"label": "Job Offer Term Template", "link_to": "Job Offer Term Template", "link_type": "DocType"},
		],
	},
	{
		"title": "Leaves",
		"icon": "non-profit",
		"source_workspace": "Leaves",
		"items": [
			{"label": "Holiday List", "link_to": "Holiday List", "link_type": "DocType"},
			{
				"label": "Holiday List Assignment",
				"link_to": "Holiday List Assignment",
				"link_type": "DocType",
			},
			{"label": "Leave Period", "link_to": "Leave Period", "link_type": "DocType"},
			{"label": "Leave Policy", "link_to": "Leave Policy", "link_type": "DocType"},
			{"label": "Leave Block List", "link_to": "Leave Block List", "link_type": "DocType"},
			{"label": "Leave Type", "link_to": "Leave Type", "link_type": "DocType"},
		],
	},
	{
		"title": "Shift & Attendance",
		"icon": "clock",
		"source_workspace": "Shift & Attendance",
		"items": [
			{"label": "Shift Type", "link_to": "Shift Type", "link_type": "DocType"},
			{"label": "Shift Location", "link_to": "Shift Location", "link_type": "DocType"},
			{"label": "Shift Schedule", "link_to": "Shift Schedule", "link_type": "DocType"},
			{"label": "Activity Type", "link_to": "Activity Type", "link_type": "DocType"},
			{"label": "Timesheet", "link_to": "Timesheet", "link_type": "DocType"},
		],
	},
	{
		"title": "Payroll",
		"icon": "wallet",
		"source_workspace": "Payroll",
		"items": [
			{"label": "Salary Component", "link_to": "Salary Component", "link_type": "DocType"},
			{"label": "Salary Structure", "link_to": "Salary Structure", "link_type": "DocType"},
		],
	},
	{
		"title": "Tax & Benefits",
		"icon": "accounting",
		"source_workspace": "Tax & Benefits",
		"items": [
			{"label": "Income Tax Slab", "link_to": "Income Tax Slab", "link_type": "DocType"},
			{
				"label": "Exemption Category",
				"link_to": "Employee Tax Exemption Category",
				"link_type": "DocType",
			},
		],
	},
	{
		"title": "Expenses",
		"icon": "expenses",
		"source_workspace": "Expenses",
		"items": [
			{"label": "Expense Claim Type", "link_to": "Expense Claim Type", "link_type": "DocType"},
			{"label": "Driver", "link_to": "Driver", "link_type": "DocType"},
			{"label": "Vehicle", "link_to": "Vehicle", "link_type": "DocType"},
		],
	},
	{
		"title": "Tenure & Training",
		"icon": "milestone",
		"source_workspace": "Tenure",
		"items": [
			{"label": "Employee Skill Map", "link_to": "Employee Skill Map", "link_type": "DocType"},
			{"label": "Grievance Type", "link_to": "Grievance Type", "link_type": "DocType"},
			{"label": "Training Program", "link_to": "Training Program", "link_type": "DocType"},
			{"label": "Training Event", "link_to": "Training Event", "link_type": "DocType"},
			{"label": "Training Feedback", "link_to": "Training Feedback", "link_type": "DocType"},
			{"label": "Training Result", "link_to": "Training Result", "link_type": "DocType"},
		],
	},
	{
		"title": "Performance",
		"icon": "star",
		"source_workspace": "Performance",
		"items": [
			{"label": "Appraisal Template", "link_to": "Appraisal Template", "link_type": "DocType"},
			{"label": "KRA", "link_to": "KRA", "link_type": "DocType"},
			{
				"label": "Employee Feedback Criteria",
				"link_to": "Employee Feedback Criteria",
				"link_type": "DocType",
			},
		],
	},
	{
		"title": "System Settings",
		"icon": "settings",
		"source_workspace": "All",
		"items": [
			{
				"label": "HR Settings",
				"link_to": "HR Settings",
				"link_type": "DocType",
				"is_single": True,
				"check_fields": ["leave_approval_notification_template", "emp_created_by"],
			},
			{
				"label": "Payroll Settings",
				"link_to": "Payroll Settings",
				"link_type": "DocType",
				"is_single": True,
				"check_fields": ["payroll_based_on", "email_salary_slip_to_employee"],
			},
		],
	},
]

HR_SETUP_WORKSPACE = "HR Setup"
HR_SETUP_SIDEBAR = "HR Setup"
