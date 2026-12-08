{
    'name': 'Petshop Plus',
    'summary': 'Extension module for Petshop',
    'author': 'course.minhng.info',
    'version': '19.0.0.1',
    'depends': [
        'petshop',
        'point_of_sale',    # <- add: required to extend POS frontend
    ],   # required: depends on petshop
    'data': [
        'security/ir.model.access.csv',
        'views/petshop_pet_views.xml',   # <- add view file
        'views/petshop_species_views.xml',
        'views/petshop_cage_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            # 'petshop_plus/static/src/xml/pos_category_templates.xml',   # Solution 1 (disabled)
            'petshop_plus/static/src/css/pos_category.css',               # Solution 2: CSS
            'petshop_plus/static/src/js/pos_store.js',   # <- add this line
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
}
