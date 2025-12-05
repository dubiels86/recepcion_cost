from odoo import models, fields

class StockMove(models.Model):
    _inherit = 'stock.move'
    
    reception_cost = fields.Float(
        string='Costo Unitario',
        help='Costo unitario para esta recepción'
    )