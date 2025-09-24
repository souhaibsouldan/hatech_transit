'''
Created on Jun 13, 2020

@author: makaab
'''
from odoo import api, fields, models, _
from _datetime import date
from odoo.exceptions import ValidationError
from _datetime import date
from xlwt.antlr import ifelse
# from mock.mock import self
import logging

class account_invoice(models.Model):
    _name = 'account.move'
    _rec_name = 'atd_operation'
    _inherit = 'account.move'
    
    atd_operation = fields.Many2one('transitor.files', 'Job Number')
    
#     @api.onchange('atd_operation')
#     def onchange_for_vendor(self):
#         val = {}
#         print ("******** change atd_operationnumer for VENDOR  dans le dossier")
# #         if self.type in ('out_invoice', 'out_refund'): 
# #             print ("********  Customer Invoice")
#         if self.move_type in ('out_invoice', 'out_refund'):
#             print ("********  Vendor Bill")
#             if self.atd_operation:
#                 dossier = self.env['transitor.files'].search([('name', '=', self.atd_operation.name)])
#                 if dossier:
#                     print (dossier.name)
#                     transitor = self.env['res.partner'].search([('id', '=', dossier.transitor_id.id)])
#                     if transitor:
#                         print(transitor.name)
#                         Filestate = 'Invoiced'
# #                         dossier.update({"state":Filestate})
#                         self.partner_invoice_id=transitor.id
#                         self.partner_id=transitor.id
# #                         val = {
#                              'partner_invoice_id': transitor.id,
#                              'partner_id': transitor.id,
#                          }
#         return {'value': val}
    
#     @api.model
#     def invoice_validate(self):
#         self.write({'state':'open'})
#         print ("Confirmation d'une Facture Dans le dossier")
#         dossier = self.env['transitor.files'].search([('name','=',self.atd_operation.name)])
#         if dossier :
#             print (dossier.name)
#             if self.type in ('in_invoice', 'in_refund'): 
#                 dossier.update({"state":'Billing'})
#             elif self.type in ('out_invoice', 'out_refund'): 
#                 dossier.update({"state":'Invoiced'})
#         return self       
# #             dossier.etat_facture()

#     @api.multis
#     def action_invoice_open(self):
#         to_open_invoices = self.filtered(lambda inv: inv.state != 'open')
#         print ("Confirmation de plusieurs factures")
#         for facture in to_open_invoices : 
#             print ("facture :",facture.id)
#         return to_open_invoices
    
    @api.model
    def invoice_post(self):
        to_open_invoices = self.filtered(lambda inv: inv.state != 'posted')
        
        print ("Confirmation des factures")
        
        for facture in to_open_invoices: 
            print ("facture :", facture.id)
            
            dossier = self.env['transitor.files'].search([('name', '=', self.atd_operation.name)])
            transitor = self.env['res.partner'].search([('id', '=', dossier.transitor_id.id)])
            service_name = 0
            if dossier:
                print (dossier.name)
                if self.move_type in ('in_invoice', 'in_refund'):
                    
                    print ("facture fournisseur")
                    invoice_customer = self.env['account.move'].search([('name', '=', self.atd_operation.name + '--' + transitor.name)])
                    if invoice_customer:
                        if invoice_customer.move_type in ('out_invoice', 'out_refund'):
                            print ("Une facture Client existe déjà pour ce dossier")
                    else:
                        invoice_customer = self.env['account.move'].create({
                         'partner_id': dossier.transitor_id.id,
    #                     'currency_id': self.currency_two.id,
                        'ref': self.atd_operation.name + '--' + transitor.name,
    #                     'reference': self.partner_id.ref,
                        'move_type': 'out_invoice',
                        'state': 'draft',
    #                    'date_invoice': date.today(),
                        'atd_operation': self.atd_operation.id,
                    })
                    if (invoice_customer):
                        print ("Création d'une Facture Client")
                        for line in self.invoice_line_ids:
                            service_name = line.product_id
                            self.env['account.move.line'].create({
                                'move_id': invoice_customer.id,
                                'account_id': line.account_id.id,
                                'name': line.name,
                                'product_id': line.product_id.id,
                                'price_unit': line.price_unit,
                                'quantity': line.quantity,
                                'discount': line.discount,
                                'uom_id': line.uom_id.id,
                               'analytic_account_id': 1,
                            })
                else:
                    print ("facture Client")
                    dossier.update({"state":'Invoiced'})
                    self.write({'ref':dossier.name})
        self.write({'state':'posted'})
        return to_open_invoices
#         self.write({'state':'open'})
#         print ("Confirmation d'une Facture Dans le dossier")
#         dossier = self.env['transitor.files'].search([('name','=',self.atd_operation.name)])
#         transitor = self.env['res.partner'].search([('id', '=', dossier.transitor_id.id)])
#         service_name=0
#         if dossier :
#             print (dossier.name)
# #             if self.type in ('in_invoice', 'in_refund'): 
# #                 dossier.update({"state":'Invoiced'})
# #                 invoice_customer = self.env['account.invoice'].create({
# #                      'partner_id': self.partner_id.id,
# # #                     'currency_id': self.currency_two.id,
# #                     'name': self.atd_operation.name +'--'+transitor.name,
# #                     'reference': self.partner_id.ref,
# #                     'type': 'out_invoice',
# #                     'state': 'draft',
# # #                    'date_invoice': date.today(),
# #                     'atd_operation': self.atd_operation.id,
# #                 })
# #                 if (invoice_customer):
# #                     print ("Création d'une Facture Client")
# #                     for line in self.invoice_line_ids:
# #                         service_name=line.product_id
# #                         self.env['account.invoice.line'].create({
# #                             'invoice_id' : invoice_customer.id,
# #                             'account_id': line.account_id.id,
# #                             'name' : line.name,
# #                             'product_id' : line.product_id.id,
# #                             'price_unit': line.price_unit,
# #                             'quantity': line.quantity,
# #                             'discount': line.discount,
# #                             'uom_id': line.uom_id.id,
# #                            'analytic_account_id': 1,
# #                         })
# #                         
# #                     Timbre = self.env['product.product'].search([('id', '=', 2)])
# #                     self.env['account.invoice.line'].create({
# #                              'invoice_id' : invoice_customer.id,
# #                              'account_id': Timbre.property_account_expense_id.id,
# #                             'name' : 'Stamp Fee',
# #                             'product_id' : Timbre.id,
# #                             'price_unit': 1000,
# #                             'quantity': 1.0,
# #                             'discount': 0,
# # #                             'uom_id': Timbre.uom_id,
# # #                             'analytic_account_id': 1,
# #                         })
# # 
# #                     if(dossier.situation != 'Vehicule' and service_name.id !=4 ):
# #                         Service = self.env['product.product'].search([('id', '=', 3)])
# #                         if (self.incoterm_id.id !=16):
# #                             self.env['account.invoice.line'].create({
# #                                     'invoice_id' : invoice_customer.id,
# #                                     'account_id': Service.property_account_income_id.id,
# #                                     'name' : 'Service',
# #                                     'product_id' : Service.id,
# #                                     'price_unit': dossier.service_dossier,
# #                                     'quantity': 1.0,
# #                                     'discount': 0,
# #         #                             'uom_id': 'service',
# #         #                             'analytic_account_id': 1,
# #                                 })
# #                     
# 
#             if self.type in ('out_invoice', 'out_refund'): 
#                 dossier.update({"state":'Invoiced'})
#         return self  

#
    def action_post(self):
        print("Validation d'une facture client")
        
        for rec in self:
            dossier = rec.env['transitor.files'].search([('name', '=', rec.atd_operation.name)], limit=1)
            
            if dossier:
                print(dossier.name)
                
                # Ensure move is in 'draft' state before proceeding
                if rec.state == 'draft' and rec.move_type == 'out_invoice':
                    dossier.update({"state": 'Invoiced'})
                
                # Set payment_reference but do not manually set state to 'posted'
                rec.payment_reference = dossier.name
            
            # Ensure all moves are properly posted
            rec._post(soft=False)
            
            # Update line names only if dossier exists
            if dossier:
                for line in rec.line_ids:
                    if not line.name:
                        line.name = f"{dossier.name} - {dossier.reference_dossier}"
        return self

         

   
    def action_create_payments(self):
        print("Paiement d'une Facture Dans le dossier")
        
        for rec in self:
            dossier = rec.env['transitor.files'].search([('name', '=', rec.atd_operation.name)], limit=1)
            
            if dossier:
                print(dossier.name)
                
                # Ensure move is posted before marking it as paid
                if rec.state == 'posted' and rec.move_type == 'out_invoice':
                    dossier.write({"state": 'Paid'})
            
            # Update payment_state on the invoice
            rec.payment_state = 'paid'
            dossier.write({"state": 'Paid'})
        
        return self
        
#    

    def generate_customer_invoice(self):
            dossier = self.env['transitor.files']
            dossierName = "1"         
            for order in self:
                if (dossierName == "1"):
                    dossier = dossier.search([('name', '=', self.atd_operation.name)])
                    dossierName = dossier.name
                    print(order.atd_operation.name)
                if (order.atd_operation.name != dossier.name):
                    print("différent du dossier", order.atd_operation.name)
                    
            return dossier

    def _get_nbr_container(self):
        print("******** change statut dossier en traitement")
        file = self.env['transitor.files'].search([('name', '=', self.atd_operation.name)])
        nbre_container = 0
        if file:
            nbre_container = file.container_20 + file.container_40
        return nbre_container
    
    def add_autolines(self):
        print("******** COMPLETER LA FACTURE")
        transitor = self.env['res.partner'].search([('id', '=', self.partner_id.id)])
        
        dossier = self.env['transitor.files'].search([('name', '=', self.atd_operation.name)])
              
        
        if not transitor:
            raise ValidationError(_("Merci de compléter cette facture"))
        
            
        
        else :
            
            print(transitor.name)
            
            if (transitor.name == 'ATD'):
                quantity = self._get_nbr_container()
                
              
                print("******** DOSSIER", dossier.name)
               
                Declaration = self.env['product.product'].search([('default_code', '=', 'declaration')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,                
                    'account_id': Declaration.property_account_expense_id.id,
                    'name': Declaration.name,
                    'product_id': Declaration.id,
                    'quantity': 1,
                    'price_unit': Declaration.standard_price,
                    
                })
                
                
                Seal = self.env['product.product'].search([('default_code', '=', 'seal')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': Seal.property_account_expense_id.id,
                    'name': Seal.name,
                    'product_id': Seal.id,
                    'quantity': quantity,
                    'price_unit': Seal.standard_price,
                   
                })
                
                GatePass = self.env['product.product'].search([('default_code', '=', 'gatepass')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': GatePass.property_account_expense_id.id,
                    'name': GatePass.name,
                    'product_id': GatePass.id,
                    'quantity': quantity,
                    'price_unit': GatePass.standard_price,
                })
    
                Timbre = self.env['product.product'].search([('default_code', '=', 'stamp')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,                
                    'account_id': Timbre.property_account_expense_id.id,
                    'name': Timbre.name,
                    'product_id': Timbre.id,
                    'quantity': 1,
                    'price_unit': Timbre.standard_price,
                    
                })  
                    
                Commission = self.env['product.product'].search([('default_code', '=', 'commission_atd')])
#                facture = self.env['account.move'].search([('atd_operation', '=', dossier.atd_operation)])
                amount_total = 0.0
                for line in self.invoice_line_ids:
                    amount_total = amount_total + line.price_subtotal
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': Commission.property_account_expense_id.id,
                    'name': Commission.name,
                    'product_id': Commission.id,
                    'quantity': 1,
                    'price_unit': amount_total * 0.05,
                    
                })
    
                Service = self.env['product.product'].search([('name', '=', 'Service')])
                service_price = dossier._get_servicedossier() 
                print("******** DOSSIER SERVICE", service_price)
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': Service.property_account_expense_id.id,
                    'name': Service.name,
                    'product_id': Service.id,
                    'quantity': 1,
                    'price_unit': service_price,
                    
                })
            
            elif (transitor.name == 'RTA'):
                quantity = self._get_nbr_container()
                
              
                print("******** DOSSIER RTA", dossier.name)
               
                Declaration = self.env['product.product'].search([('name', '=', 'Declaration')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,                
                    'account_id': Declaration.property_account_expense_id.id,
                    'name': Declaration.name,
                    'product_id': Declaration.id,
                    'quantity': 1,
                    'price_unit': Declaration.standard_price,
                    
                })
                print("******** ARTICLE DECLARATION ***************", Declaration.name)
                Seal = self.env['product.product'].search([('name', '=', 'Seal Fee')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': Seal.property_account_expense_id.id,
                    'name': Seal.name,
                    'product_id': Seal.id,
                    'quantity': quantity,
                    'price_unit': Seal.standard_price,
                   
                })
                print("******** ARTICLE SEAL ***************", Seal.name)
                GatePass = self.env['product.product'].search([('name', '=', 'Gate Pass')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': GatePass.property_account_expense_id.id,
                    'name': GatePass.name,
                    'product_id': GatePass.id,
                    'quantity': quantity,
                    'price_unit': GatePass.standard_price,
                })
                print("******** ARTICLE GATEPASS ***************", GatePass.name)
                Timbre = self.env['product.product'].search([('name', '=', 'Stamp fee')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,                
                    'account_id': Timbre.property_account_expense_id.id,
                    'name': Timbre.name,
                    'product_id': Timbre.id,
                    'quantity': 1,
                    'price_unit': Timbre.standard_price,
                    
                })  
                print("******** ARTICLE Timbre ***************", Timbre.name)
                Commission = self.env['product.product'].search([('name', '=', 'Commission 5%')])
#                facture = self.env['account.move'].search([('atd_operation', '=', dossier.atd_operation)])
                amount_total = 0.0
                for line in self.invoice_line_ids:
                    amount_total = amount_total + line.price_subtotal
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': Commission.property_account_expense_id.id,
                    'name': Commission.name,
                    'product_id': Commission.id,
                    'quantity': 1,
                    'price_unit': amount_total * 0.05,
                    
                })
                print("******** ARTICLE Commission ***************", Commission.name)
                Service = self.env['product.product'].search([('name', '=', 'Service')])
                service_price = dossier._get_servicedossier() 
                print("******** DOSSIER SERVICE", service_price)
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': Service.property_account_expense_id.id,
                    'name': Service.name,
                    'product_id': Service.id,
                    'quantity': 1,
                    'price_unit': service_price,
                    
                })      
                print("******** ARTICLE Service ***************", Service.name)
            else :
                quantity = self._get_nbr_container()               
                gate_pass_eth = self.env['product.product'].search([('default_code', '=', 'gate_pass_eth')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': gate_pass_eth.property_account_expense_id.id,
                    'name': gate_pass_eth.name,
                    'product_id': gate_pass_eth.id,
                    'quantity': quantity,
                    'price_unit': gate_pass_eth.standard_price,
                   
                })
                
                               
                documentation = self.env['product.product'].search([('default_code', '=', 'documentation')])
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': documentation.property_account_expense_id.id,
                    'name': documentation.name,
                    'product_id': documentation.id,
                    'quantity': 1,
                    'price_unit': documentation.standard_price,
                   
                })
                
                Service = self.env['product.product'].search([('name', '=', 'Service')])
                service_price = dossier._get_servicedossier() 
                print("******** DOSSIER SERVICE", service_price)
                self.env['account.move.line'].with_context(
                check_move_validity=False).create({
                    'move_id': self.id,
                    'partner_id':dossier.transitor_id.id,
                    'account_id': Service.property_account_expense_id.id,
                    'name': Service.name,
                    'product_id': Service.id,
                    'quantity': 1,
                    'price_unit': service_price,
                    
                })
                   
        return self


class Account_Invoice_Line(models.Model):
    _name = "account.move.line"
#     _description = "Invoice Line"
    _order = "move_id,sequence,id"
#    _rec_name='atd_operation'
    _inherit = 'account.move.line'

# je localise erreur ici
# @api.depends('price_unit', 'discount', 'invoice_line_tax_ids', 'quantity',
#        'product_id', 'invoice_id.partner_id', 'invoice_id.currency_id', 'invoice_id.company_id',
#        'invoice_id.date_invoice', 'invoice_id.date','invoice_id.atd_operation')
#    @api.one
    @api.depends('price_unit', 'discount', 'tax_ids', 'quantity',
        'product_id', 'move_id.partner_id', 'move_id.currency_id', 'move_id.company_id',
        'move_id.date_invoice', 'move_id.date', 'move_id.atd_operation')
    def _compute_price(self):
        currency = self.move_id and self.move_id.currency_id or None
        product_name = self.product_id.name
        print ("****************************** COMPUTE PRICE")
        if product_name == "Service":
            dossier = self.env['transitor.files'].search([('id', '=', self.move_id.atd_operation.id)])
            if dossier:
                self.price_unit = dossier._get_servicedossier()
        
        price = self.price_unit * (1 - (self.discount or 0.0) / 100.0)
        taxes = False
        if self.tax_ids:
            taxes = self.tax_ids.compute_all(price, currency, self.quantity, product=self.product_id, partner=self.move_id.partner_id)
        self.price_subtotal = price_subtotal_signed = taxes['total_excluded'] if taxes else self.quantity * price
        self.price_total = taxes['total_included'] if taxes else self.price_subtotal
        if self.move_id.currency_id and self.move_id.currency_id != self.move_id.company_id.currency_id:
            currency = self.move_id.currency_id
            date = self.move_id._get_currency_rate_date()
            price_subtotal_signed = currency._convert(price_subtotal_signed, self.move_id.company_id.currency_id, self.company_id or self.env.user.company_id, date or fields.Date.today())
        sign = self.move_id.move_type in ['in_refund', 'out_refund'] and -1 or 1
        self.price_subtotal_signed = price_subtotal_signed * sign

#     def _set_currency(self):
#         company = self.invoice_id.company_id
#         currency = self.invoice_id.currency_id
#         print ("****************************** CURRENCY")
#         if company and currency:
#             if company.currency_id != currency:
#                 product_name=self.product_id._get_invoice_line_name_from_product()
#                 if product_name=="Service":
#                     dossier = self.env['transitor.files'].search([('id','=',self.invoice_id.atd_operation.id)])
#                     if dossier :
#                         self.price_unit=dossier._get_servicedossier2()
#                     else:
#                         self.price_unit = self.price_unit * currency.with_context(dict(self._context or {}, date=self.invoice_id.date_invoice)).rate

#     @api.onchange('product_id')
#     def _onchange_product_id(self):
#         domain = {}
#         print ("****************************** ON CHANGE PRODUCT ID")
#         if not self.invoice_id:
#             return
# 
#         part = self.invoice_id.partner_id
#         job_number=self.invoice_id.atd_operation.id
#         fpos = self.invoice_id.fiscal_position_id
#         company = self.invoice_id.company_id
#         currency = self.invoice_id.currency_id
#         type = self.invoice_id.type
#         
#         
#         if not part:
#             warning = {
#                     'title': _('Warning!'),
#                     'message': _('You must first select a partner.'),
#                 }
#             return {'warning': warning}
# 
#         if not self.product_id:
#             if type not in ('in_invoice', 'in_refund'):
#                 self.price_unit = 0.0
#             domain['uom_id'] = []
#         else:
#             self_lang = self
#             if part.lang:
#                 self_lang = self.with_context(lang=part.lang)
# 
#             product = self_lang.product_id
#             account = self.get_invoice_line_account(type, product, fpos, company)
#             if account:
#                 self.account_id = account.id
#             self._set_taxes()
# 
#             product_name = self_lang._get_invoice_line_name_from_product()
#             if product_name != None:
#                 self.name = product_name
#             prix_service=0.0
#             if product_name=="Service":
#                     dossier = self.env['transitor.files'].search([('id','=',job_number)])
#                     if dossier :
#                         prix_service=dossier._get_servicedossier3()
#                    
#                 
#             if not self.uom_id or product.uom_id.category_id.id != self.uom_id.category_id.id:
#                 self.uom_id = product.uom_id.id
#             domain['uom_id'] = [('category_id', '=', product.uom_id.category_id.id)]  #,('price_unit','=', prix_service)
# 
#             if company and currency:
#                 
#                 if self.uom_id and self.uom_id.id != product.uom_id.id:
# #                    if product_name!="Service":
#                         self.price_unit = product.uom_id._compute_price(self.price_unit, self.uom_id)
# #                     else :
# #                         self.price_unit=prix_service
# #        self.update({'price_unit': prix_service})
#         return {'domain': domain}
    
    def _get_invoice_line_name_from_product(self):
        """ Returns the automatic name to give to the invoice line depending on
        the product it is linked to.
        """
        self.ensure_one()
        if not self.product_id:
            return ''
        invoice_type = self.move_id.move_type
        rslt = self.product_id.partner_ref
        if invoice_type in ('in_invoice', 'in_refund'):
            if self.product_id.description_purchase:
                rslt += '\n' + self.product_id.description_purchase
        else:
            if self.product_id.description_sale:
                rslt += '\n' + self.product_id.description_sale

        return rslt
    
    # @api.onchange('account_id')
    # def _onchange_account_id(self):
    #     if not self.account_id:
    #         return
    #     if not self.product_id:
    #         fpos = self.move_id.fiscal_position_id
    #         if self.move_id.move_type in ('out_invoice', 'out_refund'):
    #             default_tax = self.move_id.company_id.account_sale_tax_id
    #         else:
    #             default_tax = self.move_id.company_id.account_purchase_tax_id
    #         self.tax_ids = fpos.map_tax(self.account_id.tax_ids or default_tax, partner=self.partner_id)
    #     elif not self.price_unit:
    #         self._set_taxes()
            
