# -*- coding: utf-8 -*-

from odoo import api, fields, models, _

class transitor_agrement(models.Model):
    _name = 'transitor.agrement'
    _description = 'Agrement'
    _rec_name = 'name'
    _order = "name desc"

    def _get_agrement_sequence(self):
        #        obj_sequence = self.pool.get('ir.sequence')
        sequence = self.env['ir.sequence'].search([('code', '=', 'transitor_agrement.name')])
        #         next= sequence.get_next_char(sequence.number_next_actual)
        _get_numero_operation = sequence.next_by_code('transitor_agrement.name')
        return _get_numero_operation

    transitor_id = fields.Many2one('res.partner', 'Customer')
    name = fields.Char(string="Agrement Number ", default=_get_agrement_sequence)
    #     price_import_with_conteneur20= fields.Float(string='Import With Conteneur 20')
    #     price_import_with_conteneur40= fields.Float(string='Import With Conteneur 40')
    #     price_import_without_conteneur20= fields.Float(string='Import Without Conteneur 20')
    #     price_import_without_conteneur40= fields.Float(string='Import Without Conteneur 40')
    #     price_export_with_conteneur20= fields.Float(string='Export With Conteneur 20')
    #     price_export_with_conteneur40= fields.Float(string='Export With Conteneur 40')
    #     price_export_without_conteneur20= fields.Float(string='Export Without Conteneur 20')
    #     price_export_without_conteneur40= fields.Float('Export Without Conteneur 40')
    #     price_petit_vehicule= fields.Float(string='Petit Vehicule')
    #     price_moyen_vehicule= fields.Float(string='Moyen Vehicule')
    #     price_grand_vehicule= fields.Float(string='Grand Vehicule')
    price_x = fields.Float(string='X')
    price_y = fields.Float(string='Y')
    rate = fields.Float(string='Rate')
    hasimport = fields.Boolean('Import')
    hasexport = fields.Boolean('Export')
    haslocal = fields.Boolean('Local')
    hascontainer = fields.Boolean('Container')
    hasvehicule = fields.Boolean('Vehicule')
    hasbulk = fields.Boolean('Bulk')

    line_ids = fields.One2many('transitor.agrement.line', 'agrement_id', 'Lines')

#    @api.multi
    def write(self, values):
        print("******** update agrement")
        print("******** name agrement", self.name)
        print("******** id agrement", self.id)
        print("******** line agrement", values['line_ids'])
        lines = self.env['transitor.agrement.line'].search([('agrement_id', '=', self.name)])
        print("******** lines agrement", lines)
        for line in values['line_ids']:
            if line[0] != 0:
                agg_line = self.env['transitor.agrement.line'].search([('id', '=', line[1])])
                print("******** line ", agg_line.goods_type)
                if agg_line.goods_type:
                    if agg_line.goods_type == 'Container':
                        values['hascontainer'] = True

                    elif agg_line.goods_type == 'Bulk':
                        values['hasbulk'] = True

                    elif agg_line.goods_type == 'Vehicule':
                        values['hasvehicule'] = True

                if agg_line.dossier_type:
                    if agg_line.dossier_type == 'Import':
                        values['hasimport'] = True

                    elif agg_line.dossier_type == 'Export':
                        values['hasexport'] = True

                    elif agg_line.dossier_type == 'Local':
                        values['haslocal'] = True

            else:
                print("******** new line ", line[2]['dossier_type'])

        #             if agg_line.dossier_type :
        #                 if agg_line.dossier_type == 'Import' :
        #                     values['hasimport'] = True
        #                 elif agg_line.dossier_type == 'Export' :
        #                     values['hasexport']= True
        #                 elif agg_line.dossier_type == 'Local' :
        #                     values['haslocal'] = True

        # here you can do accordingly
        #         self.update(values)
        agg = super(transitor_agrement, self).write(values)

        return agg


class transitor_agrement_line(models.Model):
    _name = 'transitor.agrement.line'
    _description = 'Agrement Line'

    agrement_id = fields.Many2one('transitor.agrement', 'Agrement', ondelete='cascade')
    container_size = fields.Selection([('20P', '20P'), ('40P', '40P')], "Container Size")
    type_vehicule = fields.Selection([('Petit', 'Petit'), ('Moyen', 'Moyen'), ('Grand', 'Grand')], "Vehicle Type")
    goods_type = fields.Selection([('Container', 'Container'), ('Bulk', 'Bulk'), ('Vehicule', 'Vehicule')],
                                  "Goods Type", size=32)
    situation = fields.Selection([('With', 'With'), ('Without', 'Without')], "Situation", size=32)
    dossier_type = fields.Selection([('Import', 'Import'), ('Export', 'Export'), ('Local', 'Local')], "Type du Dossier",
                                    size=32)
    amount = fields.Float(string='Montant')
    amount_20 = fields.Float(string='Montant 20P')
    amount_40 = fields.Float(string='Montant 40P')
    price_x = fields.Float(string='X')
    price_y = fields.Float(string='Y')
    rate = fields.Float(string='Rate')

    @api.onchange('dossier_type')
    def onchange_dossiertype(self):
        val = {}
        print("********  onchange dossiertype values")
        print('Dossier type  :', self.dossier_type)
        print('Agrement ID  :', self.agrement_id)
        print('Agrement ID 2 :', self.agrement_id.id)
        #         agrement = self.env['transitor.agrement'].search([('name','=',self.agrement_id)])
        #         print ('AGREMENT :',agrement.name)
        #         print ('PARENT ID  :',self.parent_id)

        #         if(goods) :
        #             val = {
        #                             'poids': goods.poids,
        #                             'quantity': goods.quantity,
        #                             'numberofpackages': goods.numberofpackages,
        #                             'good_type': goods.goods_type,
        #                             'volume' : goods.volume,
        #                             'unite_type' : goods.unite_type,
        #                             'description' :goods.description,
        #                         }
        #
        return {'value': val}
#


#_name = 'transitor.agrement'
    #_description = 'Agrement'

    #transitor_id= fields.Many2one('res.partner','Customer')
    #name= fields.Char(string="Agrement", size=64)
    #price_import_with_conteneur20= fields.Float(string='Import With Conteneur 20')
    #price_import_with_conteneur40= fields.Float(string='Import With Conteneur 40')
    #price_import_without_conteneur20= fields.Float(string='Import Without Conteneur 20')
    #price_import_without_conteneur40= fields.Float(string='Import Without Conteneur 40')
    #price_export_with_conteneur20= fields.Float(string='Export With Conteneur 20')
    #price_export_with_conteneur40= fields.Float(string='Export With Conteneur 40')
    #price_export_without_conteneur20= fields.Float(string='Export Without Conteneur 20')
    #price_export_without_conteneur40= fields.Float('Export Without Conteneur 40')
    #price_petit_vehicule= fields.Float(string='Petit Vehicule')
    #price_moyen_vehicule= fields.Float(string='Moyen Vehicule')
    #price_grand_vehicule= fields.Float(string='Grand Vehicule')
    #price_x= fields.Float(string='X')
    #price_y= fields.Float(string='Y')r
    #rate= fields.Float(string='Rate')
#
