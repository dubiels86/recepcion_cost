from odoo import models

class StockPicking(models.Model):
    _inherit = 'stock.picking'
    
    def button_validate(self):
        result = super().button_validate()
        if self.picking_type_id.code == 'incoming':
            self._update_product_costs()
        return result
    
    def _update_product_costs(self):
        for move in self.move_ids:
            if move.reception_cost > 0 and move.quantity_done > 0:
                product = move.product_id
                current_qty = product.qty_available - move.quantity_done
                current_cost = product.standard_price
                received_qty = move.quantity_done
                new_cost = move.reception_cost
                
                if current_qty > 0:
                    total_value = (current_qty * current_cost) + (received_qty * new_cost)
                    total_qty = current_qty + received_qty
                    weighted_cost = total_value / total_qty
                else:
                    weighted_cost = new_cost
                
                product.standard_price = weighted_cost