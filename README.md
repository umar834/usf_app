### USF App

USF App

### UI Theme

This app applies a custom desk and website theme using brand color **#004435** (deep green) with white surfaces. After changing styles under `usf_app/public/scss/`, rebuild assets:

```bash
bench build --app usf_app
bench clear-cache
```

Theme sources live in `usf_app/public/scss/usf/`. Desk loads `usf_theme.bundle.css`; website/login loads `usf_theme_web.bundle.css`.

### Hidden modules

ERPNext modules can be hidden from the desk (sidebar, app launcher, workspaces). Edit `usf_app/hidden_modules.py` → `HIDDEN_MODULES`, then run:

```bash
bench --site <your-site> execute usf_app.hidden_modules.hide_modules_in_database
bench clear-cache
```

Currently hidden: **Quality Management** (Quality workspace / icon).

### HR module (HRMS)

- **Frappe HR** is renamed to **HR** in the app launcher and desk.
- **HR Setup** workspace consolidates all prerequisite masters from every HR workspace’s Setup menu (Organization, Recruitment, Leaves, Payroll, etc.).
- Sidebar links that are not configured yet show in **orange** (no records / settings not filled).

To re-apply after HRMS updates:

```bash
bench --site <your-site> execute usf_app.hr.setup.sync_hr_setup_workspace
bench --site <your-site> execute usf_app.hr.branding.rename_hrms_app_display
bench clear-cache
```

Edit prerequisites in `usf_app/hr/setup_config.py`.

### Branding

- Full logo: `usf_app/public/images/usf_logo.png` (login & splash)
- Icon: `usf_app/public/images/usf_logo_icon.png` (sidebar, navbar, favicon)
- Replace these files to update branding, then run `bench build --app usf_app` and `bench clear-cache`

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch dev
bench install-app usf_app
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/usf_app
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade
### CI

This app can use GitHub Actions for CI. The following workflows are configured:

- CI: Installs this app and runs unit tests on every push to `develop` branch.
- Linters: Runs [Frappe Semgrep Rules](https://github.com/frappe/semgrep-rules) and [pip-audit](https://pypi.org/project/pip-audit/) on every pull request.


### License

mit
