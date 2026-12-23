# -*- coding: utf-8 -*-
# https://www.odoo.com/documentation/19.0/developer/reference/backend/module.html
{
    'name': 'Petshop',
    'summary': """Petshop Management""",
    'description': """Manage your pet shop with Odoo 19""",
    'author': 'minhng.info',
    'maintainer': 'minhng.info',
    'website': 'https://minhng.info',
    'category': 'Uncategorized', # https://github.com/odoo/odoo/blob/19.0/odoo/addons/base/data/ir_module_category_data.xml
    'version': '19.0.0.1',
    'depends': [
	    'base',    # ← add
	    'product', # ← add
        'mail', # ← add
    ],
    'data': [
        # Groups must be declared BEFORE the access CSV: the CSV references them
        'security/petshop_security.xml',
        'security/ir.model.access.csv',
        'data/mail_template.xml',
        'data/cron_vaccine_reminder.xml',   # add this line
        'data/petshop_parameter_data.xml',   # add this line
        #'data/petshop_data.xml',          # ← sample data records
        'views/report_petshop_pet.xml',      # QWeb template BEFORE the report action
        'views/report_petshop_species.xml',  # EXERCISE (Report 1): species QWeb template
        'views/petshop_report_action.xml',   # Report action AFTER
        'views/petshop_pet_views.xml',       # ← declare view
        'views/petshop_species_views.xml',   # ← declare view
        'views/petshop_cage_views.xml',
        'views/petshop_pet_meal_views.xml',
        'views/petshop_vaccine_views.xml',
        'wizard/toy_add_wizard_views.xml',    # ← add this line
        'wizard/toy_unlink_wizard_views.xml',
        'wizard/cage_assign_wizard_views.xml',
        'wizard/meal_batch_wizard_views.xml',
        'views/petshop_menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'petshop/static/src/components/counter/*',
            'petshop/static/src/components/mytable/*',   # add this line
            'petshop/static/src/components/petstatebadge/*',   # add this line
            'petshop/static/src/components/dashboard/*',   # add this line
            'petshop/static/src/components/petbadge/*',
            'petshop/static/src/components/petgenderbadge/*',
            'petshop/static/src/components/petalivebadge/*',
            'petshop/static/src/components/species_dashboard/*',
        ],
    },
    'demo': [],
    'installable': True,
    'auto_install': False,
    'application': True,
}