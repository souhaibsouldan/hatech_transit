# -*- coding: utf-8 -*-
{
    'name': 'Hatech Transit',
    'version': '14.0.1.0.0',
    'summary': 'Horn Africa Technology, Transitor system',
#     'description': """
#                     Dispatching Fles ATD.
# ===========================
#         * Add files
#         * Liste of Goods
#         """,

    'category': 'Transit',
    'version': '4.0',
    'author': 'Hatech',
    'maintainer': 'Horn Of Africa Technology',
    'company': 'Horn Of Africa Technology',
    'website': 'https://www.hornafricatech.com',
    'depends': ['base','account','web', 'sale','fleet'],
    'data': [
         'views/main_menu_file_view.xml',
         'views/transitor_files_view.xml',
         'views/transitor_operation_sequence.xml',
         'views/transitor_operation_intervenant_view.xml',
         'views/transitor_agrement_view.xml',
         'views/transitor_account_invoice.xml',
         'views/transitor_container_view.xml',
         'views/transitor_application_view.xml',
         'views/transitor_operation_status_view.xml',
         
         'security/hatech_transit_groups.xml',
         'security/ir.model.access.csv',
         
         'report/hatech_transit_report.xml',
         'report/report_job_description.xml',
         'report/report_daily.xml',
         'report/report_daily_import.xml',
         'report/report_daily_atd.xml',
         'report/report_douane.xml',
         'report/report_loading.xml',
         'report/report_waiting_truck.xml',
         'report/report_stuffing.xml',
         'report/report_gate_pass.xml',
         'report/report_number9.xml',
         'report/report_truck.xml',
         'report/report_application.xml',
         'report/report_waybill.xml',         
         'report/report_seal_invoice.xml',
         'report/report_summary_invoice.xml',
         'report/monthly_report.xml',
         'report/seal_invoice.xml',

         'data/product_data.xml',
         'data/shipping_line_data.xml',
         'data/supplier_data.xml',
        
            ],
    'images': ['hatech_transit,static/description/Logo_Files.svg'],
    'license': 'AGPL-3',
    'installable': True,
    'application': True,
    'auto_install': False,
}
