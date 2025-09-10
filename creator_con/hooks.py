app_name = "creator_con"
app_title = "Creator Consultant"
app_publisher = "Praxon Technovations"
app_description = "Application for Creator Consultant"
app_email = "avi.mathur@praxontech.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []


# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "creator_con",
# 		"logo": "/assets/creator_con/logo.png",
# 		"title": "Creator Consultant",
# 		"route": "/creator_con",
# 		"has_permission": "creator_con.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/creator_con/css/creator_con.css"
# app_include_js = "/assets/creator_con/js/creator_con.js"

# include js, css files in header of web template
# web_include_css = "/assets/creator_con/css/creator_con.css"
# web_include_js = "/assets/creator_con/js/creator_con.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "creator_con/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
doctype_js = {
    "Quotation": "public/js/quotation.js",
    # "Quotation": "public/js/button.js",
    "Supervision": "public/js/button.js",
    "Stability Certificate BMC": "public/js/button.js",
    "PLINTH STABILITY CERTIFICATE": "public/js/button.js",
    "Structure Stability Certificate": "public/js/button.js",
    "Structural Stability MIDC": "public/js/button.js",
    "TO WHOM SO EVER IT MAY CONCERN": "public/js/button.js",
    "Structural Acceptance BMC": "public/js/button.js",
    "Acceptance Letter MIDC": "public/js/button.js",
    "NMMC Supervision": "public/js/button.js",
    "Structural Design Adequacy": "public/js/button.js",
    "Column Location Certificate NMMC": "public/js/button.js",
    "Earthquake Stability Certificate": "public/js/button.js",
    "Structural Supervision Letter": "public/js/button.js",
    "DECLARATION OF STRUCTURAL ENGINEER":"public/js/button.js",
    "STRUCTURAL STABILITY COMPLETION CERTIFICATE":"public/js/button.js",
    "NMMC Acceptance letter":"public/js/button.js",
    "Structural Lift Certificate" : "public/js/button.js",
    "Factory Form 1":"public/js/button.js",
    "STRUCTURE APPOINTMENT LETTER":"public/js/button.js",
    "Site Visit":"public/js/button.js"
}

# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "creator_con/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "creator_con.utils.jinja_methods",
# 	"filters": "creator_con.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "creator_con.install.before_install"
# after_install = "creator_con.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "creator_con.uninstall.before_uninstall"
# after_uninstall = "creator_con.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "creator_con.utils.before_app_install"
# after_app_install = "creator_con.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "creator_con.utils.before_app_uninstall"
# after_app_uninstall = "creator_con.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "creator_con.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

doc_events = {
    "Quotation": {
        "autoname": "creator_con.apis.quotation.autoname"
    },
    "Project": {
        "autoname": "creator_con.apis.project.autoname"
    }

}


# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"creator_con.tasks.all"
# 	],
# 	"daily": [
# 		"creator_con.tasks.daily"
# 	],
# 	"hourly": [
# 		"creator_con.tasks.hourly"
# 	],
# 	"weekly": [
# 		"creator_con.tasks.weekly"
# 	],
# 	"monthly": [
# 		"creator_con.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "creator_con.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "creator_con.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "creator_con.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["creator_con.utils.before_request"]
# after_request = ["creator_con.utils.after_request"]

# Job Events
# ----------
# before_job = ["creator_con.utils.before_job"]
# after_job = ["creator_con.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"creator_con.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

fixtures = [
    {
        "doctype": "Print Format",
        "filters": {
            "name": ["in", ["Certificate Print","Quotation Print Format","SUPERVISION LIST","Acceptance Letter","STRUCTURAL STABILITY","Column Location Certificate NMMC","Earthquake","Adequacy","Structural Supervision Letter","Structural Acceptance BMC","TO WHOM SO EVER IT MAY CONCERN","PLINTH STABILITY CERTIFICATE","Stability Certificate BMC","DECLARATION OF STRUCTURAL ENGINEER.","STRUCTURAL STABILITY COMPLETION CERTIFICATE","NMMC Acceptance letter","NMMC Supervision","Structural Lift Certificate","Factory Form 1","STRUCTURE APPOINTMENT LETTER","Site Visit""]]
        }
    },
    {
        "doctype": "Client Script",
        "filters": {
            "name": ["in", ["HTML to PDF", "Project Creation"]]
        }
    }
]

