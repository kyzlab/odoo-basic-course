{
    'name': 'Petshop Plus',
    'summary': 'Extension module for Petshop',
    'author': 'course.minhng.info',
    'version': '19.0.0.1',
    # point_of_sale: required to extend the POS frontend (lesson 6)
    'depends': ['petshop', 'point_of_sale'],   # required: depends on petshop
    'data': [
        'security/ir.model.access.csv',
        'views/petshop_pet_views.xml',   # <- add view file
        'views/petshop_species_views.xml',
        'views/petshop_cage_views.xml',
    ],
    # POS has its own asset bundle; every file extending the POS frontend
    # must be declared here, otherwise it is never loaded
    'assets': {
        'point_of_sale._assets_pos': [
            # Exercise 1: CSS color for the selected category
            'petshop_plus/static/src/css/pos_category_selected.css',
            # Exercise 2: QWeb template adding "*" after the category name
            'petshop_plus/static/src/xml/pos_category_star.xml',
            # Exercise 3: patch blocking search keywords shorter than 2 chars
            'petshop_plus/static/src/js/pos_store_short_keyword.js',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
}
