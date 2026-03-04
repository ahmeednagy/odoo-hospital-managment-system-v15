from odoo import api, fields, models, _

class HospitalPharmacy(models.Model):
    _name = 'hospital.pharmacy'
    _description = 'Hospital Pharmacy'

    product_id = fields.Many2one('product.product',string='Product',required=True)
    sl_no = fields.Integer(string="SNO")
    price = fields.Float(related='product_id.list_price', string='Price')
    qty = fields.Integer('Quantity',required=True)
    appointment_id = fields.Many2one('hospital.appointment',string='Appointment')
    currency_id = fields.Many2one('res.currency', related='appointment_id.currency_id')
    price_subtotal = fields.Monetary(string='Subtotal', compute='_compute_price_subtotal', currency_field='currency_id', store=True)


    @api.depends('price', 'qty')
    def _compute_price_subtotal(self):
        for rec in self:
            rec.price_subtotal = rec.price * rec.qty
