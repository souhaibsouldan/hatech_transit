# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from dataclasses import field
#from build.lib.odoo.tools.func import default
#from custom.addons import hatech_transit

class transitor_container(models.Model):
	_name = "transitor.container"
	_description = "Transitor Container"
	
	def _get_container_name(self):
		x={}
		for record in self.browse(): 
			x[record.id] = (record.dossiers_id, "/", record.goods_type, "/",record.container_number)
			print (x)
		return x
	

	# nouveau champs 
	container_inside= fields.Selection([('EMPTY','EMPTY'),('FULL','FULL')],"Container Desc")
	container_typ = fields.Selection([
        ('dry', 'Dry'),
        ('HIGHCUBE', 'High Cube'),
        ('REEFER', 'Reefer'),
        ('OPENTOP', 'Open Top'),
        ('flatrack', 'Flat Rack'),
        ('FRFIXEDEND', 'FR Fixed End'),
        ('FOOTCONTAINER', 'Foot Container')
    ], string="Container Type")
	# **** UPDATE 10/03/2023 ****
	container_size= fields.Selection([('20P','20P'),('40P','40P'),('45P','45P')],"Container Size")	
	# ********
	dossiers_id= fields.Many2one('transitor.files', 'N° Dossier', ondelete='cascade', select=True)
	transitor_id = fields.Many2one('res.partner', related='dossiers_id.transitor_id', string='Client',store=True)
# 	dossier_type= fields.Char(related='dossiers_id.goods_type',"Goods Type",size=32,store=True)
	container_number= fields.Char(string="Number")
	name = fields.Char(string='Name',related='container_number',store=True)
	numero_seal= fields.Char(string="Seal N° ", size=32)
	poids= fields.Float(string="Weight (en KG)")
	total_weight= fields.Float(string="Weight (en KG)")
	volume= fields.Float(string="Volume (en cbm)")
	quantity= fields.Integer(string="Quantity")
	numberofpackages= fields.Integer(string="Number of packages")
	
	type_vehicule= fields.Selection([('Petit','Petit'),('Moyen','Moyen'),('Grand','Grand')],"vehicle Type")	
	goods_type= fields.Selection([('Container','Container'),('break', 'Break Bulk'),('Bulk','Bulk'),('Vehicule','Vehicule'), ('others', 'others')],"Goods Type",size=32)
	numero_booking= fields.Char(string="Booking number ", size=32) 
	certification= fields.Char(string="Certification ", size=32) 
	description= fields.Char(string="Description ", size=32) 
	stuffing_date= fields.Date(string="Stuffing Date")
	unite_type = fields.Many2one('transitor.unite.type', 'Unite Type', select=True)
	destination_goods= fields.Many2one('transitor.application.localisation','Destination Goods',size=32)
	operations_ids = fields.One2many ('transitor.application.line', 'goods_id', 'Opérations')
	
	numero_truck=fields.Many2one('fleet.vehicle','Truck Plate N°')
	numero_empty_truck=fields.Many2one('fleet.vehicle','Empty load Truck Plate N°')
	transfert_date= fields.Date("Transfert to ZF Date")
	
	invoiced_date = fields.Date(string="Invoiced Date ")
	driver = fields.Char(string="Dirver Name ")
	phone = fields.Char(string="Dirver Phone ")
	truck_plate_num = fields.Many2one('fleet.vehicle','Truck Plate N°')
	arrived_date = fields.Date(string="Arrived Date ")
	transfert_date = fields.Date(string="Transfert Date ")
	return_date = fields.Date(string="Return empty container Date ")
	empty_report_date = fields.Date(string="Cargo loaded and empty reported Date")	
	invoiced = fields.Boolean()
	store_id = fields.Many2one('transitor.unite.type', 'Unite Type', select=True)
	offloader_id= fields.Many2one('transitor.unite.type', 'Unite Type', select=True)
#	delivery_mode = fields.Selection([(1,'Direct'),(2,'Indirect')],"Delivery mode")
	date_loaded_eth= fields.Date(string="Cargo Eth loaded date ")
	loaded_truck_numero= fields.Many2one('fleet.vehicle','Loaded Truck Plate N°')
	loaded_quantity = fields.Integer("Loaded quantity")
#	storage = fields.Function(_compute_storage_days)
	agrement = fields.Integer("Agrement")
#	price= fields.Function()
	note =fields.Text("Note")
	
	
	
	
	@api.model
	def create(self,values):
		print("**************************** Creation Container ")
		
		
		goods = super(transitor_container, self).create(values)
		dossier = self.env['transitor.files'].search([('id','=',goods.dossiers_id.id)])
		print("**************************** Dossier ",dossier.name)
		if(dossier):
			goods.update({"goods_type":dossier.goods_type})
		return goods


class transitor_unite_type(models.Model):
	_name = 'transitor.unite.type'
	_description = 'Unite Type'

	name = fields.Char(string="Unite Type",required=True,size=32)  
	description= fields.Char(string="Description ", size=32)  	

# class transitor_destination(models.Model):
# 	_name = 'transitor.destination'
# 	_description = 'Destination'
# 
# 	name = fields.Char(string="Nom",required=True,size=32)  
# 	description= fields.Char(string="Description ", size=32)  	
	
