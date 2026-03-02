# -*- coding: utf-8 -*-
{
    'name': "Hosital Management System",

    'summary': 'Hosital Management System',

    'description': """
        Hosital Management System  
    """,

    "author": "Ahmed Nagy",
    "license": "LGPL-3",
    "website": "",
    # 'category': 'Accounting & Finance',
    'sequence': -100,
    'version': '15.0',

    # any module necessary for this one to work correctly
    'depends': ['mail', 'product', 'portal', 'website'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        # 'data/patient_tag.xml',
        'data/sequence_data.xml',

        'views/menu.xml',

        # actions / wizards (تعريف actions أولاً)
        'wizard/create_appointment_view.xml',
        'wizard/cancel_appointment_view.xml',

        # views تعتمد على actions
        'views/patient_view.xml',
        'views/appointment_view.xml',
        'views/female_patient_view.xml',
        'views/patient_tag_view.xml',
        'views/play_ground_view.xml',
        'views/res_config_settings_views.xml',
        'views/operation.xml',

        'reports/all_patient.xml',
        'reports/patient_card.xml',
        'reports/appointment.xml',
        'reports/report.xml',
        'views/portal_template_inherit.xml',
        'views/website_form.xml',
    ],


    'assets': {
        'web.assets_frontend': [
            'hospital_management_system/static/src/js/new_patient_validation.js',
            # 'hospital_management_system/static/**/*',
        ],
    },


    'demo': [

    ],

    'installable': True,
    'application': False,
    'auto_install': False,

}
