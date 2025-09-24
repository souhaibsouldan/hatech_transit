# -*- coding: utf-8 -*-
import datetime

from _cffi_backend import string
from odoo import api, fields, models, _
from odoo import exceptions
from odoo.exceptions import ValidationError


class transitor_files(models.Model):
    _name = "transitor.files"
    _inherit = ['portal.mixin', 'mail.thread', 'mail.activity.mixin']
    _description = "Transit File"
    _rec_name = 'name'
    _order = "name desc"

    def _get_numero_dossier_sequence(self):
#        obj_sequence = self.pool.get('ir.sequence')
        sequence = self.env['ir.sequence'].search([('code', '=', 'transitor_files.name')])
#         next= sequence.get_next_char(sequence.number_next_actual)
        _get_numero_dossier = sequence.next_by_code('transitor_files.name')
        return _get_numero_dossier

    def etat_entraitement(self):
        print("******** change statut dossier en traitement")
        transitor = self.env['res.partner'].search([('id', '=', self.transitor_id.id)])
        if not transitor:
            raise ValidationError(_("Merci de sélectionner le client de ce Dossier"))

        return self.update({"state": 'Processing'})

    def etat_canceled(self):
        print("******** change statut dossier en Annuler")
        transitor = self.env['res.partner'].search([('id', '=', self.transitor_id.id)])
        if not transitor:
            raise ValidationError(_("Merci de Dispatcher ce Dossier en l'affectant à une société transitaire "))

        return self.update({"state": 'Canceled'})

    def etat_cloture(self):
        print("******** change statut dossier en cloturer")
        if self.state != 'Paid':
            raise ValidationError(_('Merci de Régler les frais de ce dossier avant de le cloturer'))

        return self.update({"state": 'Closed', "date_cloture": datetime.date.today()})

    @api.depends('numero_dossier')
    def _get_atd_operation(self):
        x = {}
        for record in self.browse():
            x[record.id] = "%d%s%s" % (record.numero_dossier, "/", record.create_date[0:4])
            print(x)
            return x

    def _save_invoice(self, cr, uid, ids, fields, context=None):
        self.write(cr, uid, ids, {'account_invoice_id': fields}, context=context)
        return True

    def _get_servicedossier2(self):
        x = 200
        return x

    def _get_servicedossier3(self):
        x = 300
        return x

    def _get_servicedossier4(self):
        x = 400
        return x

    #     @api.model
#     def create(self, vals):
#         vals['name'] = self.env['ir.sequence'].next_by_code('transitor_files.name')
#         result = super(transitor_files, self).create(vals)
#         return result

    @api.model
    def create(self, vals):
        if not vals.get("name"):
            vals["name"] = self.env["ir.sequence"].next_by_code("transitor_files.name") or "/"
        return super(transitor_files, self).create(vals)

    # NOUVEAU CHAMPS ********************** 23/04/2025
    type_of_cargos = fields.Selection([('Packages', 'Packages'), ('Bundles', 'Bundles'), ('Coils', 'Coils'), ('Cartons', 'Cartons'), ('Pallets', 'Pallets')], "Type Of Cargos", size=32)
    notification_received_date = fields.Date(string="Notification Received Date", size=32)
    offloading_date = fields.Date(string="Offloading Date", size=32)
    type_custom_clearance = fields.Boolean(string="custom clearance")
    type_Transportation = fields.Boolean(string="Transportation")
    type_Lift = fields.Boolean(string="Lift on / Lift off")
    type_destuffing = fields.Boolean(string="De-stuffing")
    type_stuffing = fields.Boolean(string="stuffing")
    type_lashing = fields.Boolean(string="Lashing")
    type_unlashing = fields.Boolean(string="Unlashing")
    tarpaulin = fields.Boolean(string="Tarpaulin")
    reference_dossier_type = fields.Selection([('BL', 'BL'), ('BKG', 'BKG'), ('AWB', 'AWB'), ('TWB', 'TWB'), ('LTA', 'LTA')], "Reference Type", tracking=True , size=32)
    release_date = fields.Date(string="Release Order Received Date", size=32)
    Custom_clearance_date = fields.Date(string="Custom clearance completed Date", size=32)
    container_45 = fields.Integer(string="Number Of container 45P")
    # **************
    # NOUVEAU METHOD ********************** 23/04/2025





    # *******


    numero_dossier = fields.Integer(string="Dossier Number", tracking=True , size=32)
    reference_dossier = fields.Char(string="No", tracking=True , size=32)
   
    atd_operation = fields.Char(string="Customer file Reference", tracking=True , size=32)
    batch_number = fields.Char(string="Batch Number", tracking=True , size=32)
    tin_number = fields.Char(string="TIN", tracking=True , size=32)
    name = fields.Char(string="Name",required=False, readonly=True, copy=False)
    operation_number = fields.Char(string="Operation Number",tracking=True , size=32)
    dossier_type = fields.Selection([('Import', 'Import/Local'),('Import_transit', 'Import/Transit'), ('Export', 'Export/Local'), ('Export_transit', 'Export/Transit') , ('Aircargo', 'Air Cargo/Import'), ('Aircargo_export', 'Air Cargo/Export')], "File Type",tracking=True , size=32)
    transitor_id = fields.Many2one('res.partner', 'Customer',tracking=True , size=32)
    consignee = fields.Many2one('transitor.application.intervenant', 'Consignee',tracking=True , size=32)
    status_id = fields.Many2one('transitor.operation.status', 'Operation Status')
    description = fields.Char(string="Consign for shipment",tracking=True , size=64)
    esl_operation = fields.Char(string="ESL operation",tracking=True , size=32)
    date_arrivee = fields.Date(string="ETA",tracking=True , size=32)
    date_depart = fields.Date(string="Date Departure",tracking=True , size=32)
    sailing_date = fields.Date(string="Sailing Date",tracking=True , size=32)
    trade_route = fields.Char(string="Trade route",tracking=True , size=32)
    c_number = fields.Char(string="C Number", size=32)
    l_number = fields.Char(string="L Number", size=32)
    t_number = fields.Char(string="T Number", size=32)
    pod = fields.Char(string="Pod", default='DJJIB')
    sti_number = fields.Char(string="STI Number")
    shippingline_id = fields.Many2one('res.partner', 'Shipping Line', size=32)
    vessel = fields.Char(string='Vessel Name', tracking=True , size=32)
    demerage = fields.Boolean('Avec demarage')
#    goods_line_ids = fields.One2many ('transitor.goods.line', 'dossiers_id', 'Goods Line')
    service = fields.Float(compute="_get_servicedossier", string="Service")
#    service_dossier= _get_servicedossier
#    sale_order_id= fields.One2many('sale.order','job_number','Debours du Dossier')
    account_invoice_id = fields.One2many('account.move', 'atd_operation', 'Facture du Dossier', readonly=True)
    state = fields.Selection([('Open', 'Open'), ('Canceled', 'Canceled'), ('Processing', 'In Processing'), ('Invoiced', 'Invoiced'), ('Paid', 'Paid'), ('Closed', 'Closed')], 'Status File', default='Open')
    received_date = fields.Date(string="Docs receipt date", size=32)
    date_declaration = fields.Date(string="Declaration date")
    date_validation = fields.Datetime(string="Date de validation")
    date_traitement = fields.Datetime(string="Date de traitement")
    date_facture = fields.Datetime(string="Date de facturation")
    date_paye = fields.Datetime(string="Date de paiement")
    date_cloture = fields.Datetime(string="Date de cloture")
    commentaire = fields.Text(string="Commentaire")
    
    goods_type = fields.Selection([('Container', 'Container'),('break', 'Break Bulk'), ('Bulk', 'Bulk'), ('Vehicule', 'Vehicule'), ('others', 'others')], "Goods Type", size=32)
    situation = fields.Selection([('With', 'With'), ('Without', 'Without'), ('Bulk', 'Bulk'), ('Vehicule', 'Vehicule')], "Situation", size=32,)
    destination_goods = fields.Many2one('transitor.application.localisation', 'Destination Goods', size=32)
    origine_goods = fields.Many2one('transitor.application.localisation', 'Port of Loading', size=32)
    numero_voyage = fields.Char(string="Voyage Number", size=32)
    hs_code = fields.Char(string="HS CODE", size=32)
#     container_number= fields.Char(string="Container Number", size=32)
    total_weight = fields.Float(string="Total Weight")
    total_weight_cbm = fields.Float(string="CBM/MT")
    number_package = fields.Integer(string="Number Of Package")
    container_20 = fields.Integer(string="Number Of container 20P")
    container_40 = fields.Integer(string="Number Of container 40P")
    
    number_vehicule = fields.Integer(string="Number Of Vehicule")
    
#     waybill_ids = fields.One2many ('transitor.waybill', 'dossiers_id', 'Waybill')
#     application_ids = fields.One2many ('transitor.application', 'dossiers_id', 'Application')
    containers_ids = fields.One2many ('transitor.container', 'dossiers_id', 'Containers List')
    applications_ids = fields.One2many ('transitor.application', 'dossiers_id', 'Operations')
    invoice_ids = fields.One2many ('account.move', 'atd_operation', 'Factures')
# #
# 
# #        'name'= _get_numero_dossier_sequence,

    _sql_constraints = [('name_dossier_uniq', 'unique(name)', 'Le numéro de dossier doit être unique !')]

#    @api.depends("container_20","container_40","number_vehicule","goods_type","situation")
    def _get_servicedossier(self):
        Service = 0.0
        agrement = self.env['transitor.agrement'].search([('transitor_id', '=', self.transitor_id.id)])
        goods = self.env['transitor.container'].search([('dossiers_id', '=', self.id)])
        
        print("******** AGGREMENT", agrement.name)
        if agrement:
            print("******** AGGREMENT", agrement.name)
            rate = agrement.rate
            lines = self.env['transitor.agrement.line'].search([('agrement_id', '=', agrement.id)])  # ,('dossier_type', '=', self.dossier_type),('goods_type', '=', self.goods_type)])
            print("******** lines agrement", lines)
            for line in lines:
                print("******** line : ", line.dossier_type)
                print("******** container size : ", line.container_size)
                if self.goods_type == 'Container':
                    if line.container_size == '20P':
                        Service = Service + self.container_20 * line.amount
                        print("******** service 20 : ", Service)
                    elif line.container_size == '40P':
                        Service = Service + self.container_40 * line.amount
                        print("******** service 40 : ", Service)
                elif self.goods_type == 'Vehicule':
                    if line.type_vehicule == 'Petit':
                        Service = Service + self.number_vehicule * line.amount
                    elif line.type_vehicule == 'Moyen':
                        Service = Service + self.number_vehicule * line.amount
                    elif line.type_vehicule == 'Grand':
                        Service = Service + self.number_vehicule * line.amount
                    else:
                        Service = Service + self.number_vehicule * line.amount

            self.service = Service * rate
            #             if self.situation in ('With', 'Without'):
            #                 if self.dossier_type == 'Import' :
            #                     if self.situation == 'With' :
            #                         service = (self.container_20*agrement.price_import_with_conteneur20 + self.container_40*agrement.price_import_with_conteneur40)
            #                     elif self.situation == 'Without' :
            #                         service = (self.container_20*agrement.price_import_without_conteneur20 + self.container_40*agrement.price_import_without_conteneur40)
            #                 else :
            #                     if self.situation == 'With' :
            #                         service = (self.container_20*agrement.price_export_with_conteneur20 + self.container_40*agrement.price_export_with_conteneur40)
            #                     elif self.situation == 'Without' :
            #                         service = (self.container_20*agrement.price_export_without_conteneur20 + self.container_40*agrement.price_export_without_conteneur40)
            #             elif self.situation in ( 'Vehicule', 'Bulk'):
            #                 for good in goods :
            #                     if good.goods_type == 'Bulk' :
            #                         print ("Bulk")
            #                         if (good.poids/1000) <= good.volume :
            #                             service += good.volume*agrement.price_x + agrement.price_y
            #                         else :
            #                             service += (good.poids*agrement.price_x)/1000 + agrement.price_y
            #                     else:
            #                         print ("Vehicule")
            #                         print (good.type_vehicule)
            #                         print (agrement.price_petit_vehicule)
            #                         if good.type_vehicule == 'Petit' :
            #                                     service += 1*agrement.price_petit_vehicule
            #                         elif good.type_vehicule == 'Moyen' :
            #                                     service += 1*agrement.price_moyen_vehicule
            #                         elif good.type_vehicule == 'Grand' :
            #                                     service += 1*agrement.price_grand_vehicule
            # #
        else:
                raise ValidationError(_('Merci de saisir l aggrement du client.'))
            #
            #                 x[record.id]= service*rate
            #                 print (aggrement.name)
            #                 print (service*rate)
        return self.service 
