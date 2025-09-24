# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

class transitor_shipping_line(models.Model):
    _name='res.partner'
    _inherit = 'res.partner'


    is_shipping_line = fields.Boolean('Shipping Line')