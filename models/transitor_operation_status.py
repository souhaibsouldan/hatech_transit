# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

class transitor_operation_status(models.Model):
    _name = 'transitor.operation.status'
    _description = 'Operation Status'

    name = fields.Char(string="Operation Status",required=True)


