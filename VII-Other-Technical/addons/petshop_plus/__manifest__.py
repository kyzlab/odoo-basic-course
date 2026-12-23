{
    'name': 'Petshop Plus',
    'summary': 'Extension module for Petshop',
    'author': 'course.minhng.info',
    'version': '19.0.0.1',
    'depends': [
        'petshop',
        'point_of_sale',    # <- add: required to extend POS frontend
        'base_automation',   # EXERCISE (Scheduled Action 2): provides the base.automation model
    ],   # required: depends on petshop
    'data': [
        'security/ir.model.access.csv',
        'data/mail_template.xml',         # EXERCISE (Mail 2): welcome email template
        'data/cron_count_alive_pets.xml',          # EXERCISE (Scheduled Action 1): hourly cron
        'data/automation_vaccine_activity.xml',    # EXERCISE (Scheduled Action 2): on_create rule + server action
        'data/cron_vaccine_reminder.xml',   # add this line
        'data/petshop_parameter_data.xml',  # EXERCISE (System Parameters 1): max pets per cage param
        'views/petshop_pet_views.xml',   # <- add view file
        'views/petshop_species_views.xml',
        'views/petshop_cage_views.xml',
        'views/report_petshop_pet_inherit.xml',   # add vaccine info to the pet PDF report
    ],
    # POS has its own asset bundle; every file extending the POS frontend
    # must be declared here, otherwise it is never loaded
    'assets': {
        'point_of_sale._assets_pos': [
            # 'petshop_plus/static/src/xml/pos_category_templates.xml',   # Solution 1 (disabled)
            'petshop_plus/static/src/css/pos_category.css',               # Solution 2: CSS
            'petshop_plus/static/src/js/pos_store.js',   # <- add this line, # Exercise 3: patch blocking search keywords shorter than 2 chars
            # Exercise 1: CSS color for the selected category
            'petshop_plus/static/src/css/pos_category_selected.css',
            # Exercise 2: QWeb template adding "*" after the category name
            'petshop_plus/static/src/xml/pos_category_star.xml',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
}
