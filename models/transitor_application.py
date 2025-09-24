# -*- coding: utf-8 -*-

from odoo import api, fields, models, _

class transitor_application(models.Model):
    _name = "transitor.application"
    _description = "Transitor Operations"
    _rec_name='name'
    _order = "name desc"
    
   
    def _get_numero_operation_sequence(self):
#        obj_sequence = self.pool.get('ir.sequence')
        sequence = self.env['ir.sequence'].search([('code','=','transitor_application.name')])
#         next= sequence.get_next_char(sequence.number_next_actual)
        _get_numero_operation = sequence.next_by_code('transitor_application.name')
        return _get_numero_operation
       
    dossiers_id= fields.Many2one('transitor.files', 'Réference dossier')
    application_type= fields.Selection([('Application','Application Form'),('Waybill','Waybill'),('Number9','Number9'),('Number4','Number4'),('Number4','Number4'),('Number2','Number2'), ('Number7','Number7')],"Type Declaration", default='Number9')    
 
    name= fields.Char( string="Operation Number ",default=_get_numero_operation_sequence)
#     importer_name= fields.Char(string="Importer Name ", size=32) 
#     declarant_name= fields.Char(string="Declarant Name ", size=32) 
    client= fields.Many2one('transitor.application.intervenant','Client',size=32)
    declarant= fields.Many2one('transitor.application.intervenant','Declarant',size=32)
    importer= fields.Many2one('transitor.application.intervenant','Importer',size=32)
    code_nif= fields.Char(string="Code NIF ", size=32) 
#     importer_number= fields.Char(string="Importer Number ", size=32) 
    shippingline_id= fields.Many2one('res.partner',related='dossiers_id.shippingline_id', string='Shipping Line',store=True)
    declaration_number= fields.Char(string="Declaration Number")
    bill_ofloading= fields.Char(related='dossiers_id.reference_dossier',size=32)
    type_reference_dossier= fields.Selection(related='dossiers_id.reference_dossier_type',size=32)
    numero_voyage= fields.Char(related='dossiers_id.numero_voyage',string="Voyage Number", size=32)
    destination_goods= fields.Many2one('transitor.application.localisation','Final Destination',size=32) 
    point_sortie= fields.Many2one('transitor.application.localisation','Point de Sortie',size=32)   
    frontier_office= fields.Many2one('transitor.application.intervenant','Frontier Office',size=32)
    clearence_office= fields.Many2one('transitor.application.intervenant','Clearance Office',size=32)
    application_date= fields.Date(string="Operation Date")
    
    line_ids = fields.One2many ('transitor.application.line', 'application_id', 'Operation Lines')
    
#    @api.onchange('dossiers_id')
#    def onchange_dossier(self):
#        dossier = self.dossiers_id
#        val = {}
#        if(dossier) :
#            val =  {
#                'dossiers_id':  dossier.id
#                }
#        return {'value': val}


class transitor_application_line(models.Model):
    _name = "transitor.application.line"
    _description = "Operations Line"
    _rec_name='name'
    _order = "name desc"
    
   
    def _get_operation_line_sequence(self):
#        obj_sequence = self.pool.get('ir.sequence')
        sequence = self.env['ir.sequence'].search([('code','=','transitor_application_line.name')])
#         next= sequence.get_next_char(sequence.number_next_actual)
        _get_numero_operation = sequence.next_by_code('transitor_application_line.name')
        return _get_numero_operation
    
    
    
    
    application_id= fields.Many2one('transitor.application', 'Operation', ondelete='cascade', select=True)
    line_type= fields.Selection(related='application_id.application_type', string='Type',store=True)    
    name= fields.Char(string="Line Number ",default=_get_operation_line_sequence)
    goods_id= fields.Many2one('transitor.container', 'Marchandises')
    nomenclature_id= fields.Many2one('transitor.application.nomenclature', 'Nomenclature')
    driver_id= fields.Many2one('res.partner','Driver',size=32)  
    driver= fields.Many2one('transitor.application.intervenant','Driver',size=32)  
    transporter= fields.Many2one('transitor.application.intervenant','Transporter',size=32)
    contact= fields.Many2one('transitor.application.intervenant','Contact',size=32)
    poids= fields.Float(string="Net Weight (en KG)")
    volume= fields.Float(string="Volume (en cbm)")
    quantity= fields.Integer(string="Quantity")
    numberofpackages= fields.Integer(string="Number of packages")
    gross_weight= fields.Float(string="Gross Weight ")
    good_type= fields.Selection([('Container','Container'),('Bulk','Bulk'),('Vehicule','Vehicule')],"Goods Type",size=32)
    unite_type = fields.Many2one('transitor.unite.type', 'Unite Type', select=True)
    dossier_id= fields.Many2one('transitor.files',related='application_id.dossiers_id', string='Dossier',store=True)
    
    description= fields.Char(string="Description ", size=32) 
    truck_number= fields.Many2one('transitor.application.intervenant','Truck Plate N°')
    truck_type= fields.Selection([('Truck','Truck'),('Train','Train'),('SD','SD')],"Truck Type")
    truck_capacity =  fields.Char("Trucks Capacity", size=32)
    mark =  fields.Char("Mark", size=32)
    commodity= fields.Char(string="Commodity Code ", size=32) 
    
    transporter_id= fields.Many2one('transitor.application.intervenant','Transporter',size=32)    
    destination_goods= fields.Many2one('transitor.application.localisation','Final Destination',size=32) 
    point_sortie= fields.Many2one('transitor.application.localisation','Point de Sortie',size=32)   
    operation_date= fields.Date(string="Operation Date")
    remark= fields.Char(string="Remark ", size=32)
    
    amount= fields.Float(string="Montant")
    
    @api.model
    def create(self,values):
        print("**************************** Creation Line Operations ")
        
        
        line = super(transitor_application_line, self).create(values)
        app = self.env['transitor.application'].search([('id','=',line.application_id.id)])
        print("**************************** Operation ",app.name)
        return line
    
    @api.onchange('goods_id')
    def onchange_goods(self):
        return {'domain': {'goods_id': [('dossiers_id', '=', self.dossier_id.id)]}}
    
    @api.onchange('goods_id')
    def onchange_goods_values(self):
        val={}
        print ("******** change goods_id values")
        goods = self.env['transitor.container'].search([('id','=',self.goods_id.id)]) 
        print (goods.name)
        if(goods) :
            val = {
                            'poids': goods.poids,
                            'quantity': goods.quantity,
                            'numberofpackages': goods.numberofpackages,
                            'good_type': goods.goods_type,
                            'volume' : goods.volume,
                            'unite_type' : goods.unite_type,
                            'description' :goods.description,
                        }
#         
        return {'value': val}
    #Default values that need to be set
#     defaults = {
#     'goods_id': _get_default_goods,
#     }
    
    
class transitor_application_nomenclature(models.Model):
    _name = 'transitor.application.nomenclature'
    _description = 'Nomenclature'

    name = fields.Char(string="Nomenclature",required=True,size=32)  
    description= fields.Char(string="Description ", size=32)  
    
class transitor_application_intervenant(models.Model):
    _name = 'transitor.application.intervenant'
    _description = 'Intervenant'

    name = fields.Char(string="Nom",required=True,size=32)  
    phone = fields.Char(string="Téléphone",size=32)  
    intervenant_type= fields.Selection([
        ('Driver','Driver'),
        ('Declarant','Declarant'),
        ('Client','Client'),
        ('Contact','Contact'),
        ('Importer','Importer'),
        ('OfficierClear','Clearance Office'),
        ('OfficierFront','Frontier Office'),
        ('Transporter','Transporter')],"Type Intervenant")    
    description= fields.Text(string="Description ")  
    
#     @api.onchange('intervenant_type')
#     def onchange_intervenant_type(self):
#         val={}
#         intervenant = self.env['transitor.application.intervenant'].search([('intervenant_type','=',self.intervenant_type)])
#         if(intervenant) :
#             val = {
#                             'intervenant_type': self.env.context['intervenant_type'],                            
#                         }
# #         
#         return {'value': val}
    
class transitor_application_localisation(models.Model):
    _name = 'transitor.application.localisation'
    _description = 'Localisation'

    name = fields.Char(string="Lieu",required=True,size=32)  
    location_type= fields.Selection([
        ('0','Destination'),
        ('1','Origine'),
        ('2','Point de Sortie'),
        ('3','Point d''entrée'),
        ],"Type Localisation")    
    pays = fields.Char(string="Pays",size=32)    
    description= fields.Text(string="Description ")  
    
    @api.onchange('location_type')
    def onchange_location_type(self):
        print ("****location_type***",self.env.context['location_type'])
        val={}
        if(self.env.context['location_type']) :
            val = {
                            'location_type': self.env.context['location_type'],                            
                        }
#         
        return {'value': val}
