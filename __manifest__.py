{
    'name': 'Courier Core - Incident Log',
    'version': '18.0.1.0.0',
    'category': 'Operations',
    'summary': 'Incident Log System for BeraniExpress',
    'author': 'BeraniExpress',
    'license': 'LGPL-3',
    'depends': ['base', 'mail'],
    'data': [
        # Security access
        'security/ir.model.access.csv',

        # Views
        'views/courier_incident_views.xml',
    ],
    'installable': True,
    'application': True,
}
