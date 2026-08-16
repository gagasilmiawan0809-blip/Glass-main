{
    'name': 'Presensi',
    'version': '1.0',
    'depends': ['base', 'mahasiswa', 'mata_kuliah'],
    'data': [
        'security/ir.model.access.csv',
        'views/presensi_views.xml',
    ],
    'installable': True,
    'application': True,
}