from odoo import api, fields, models, _
from datetime import date
from dateutil.relativedelta import relativedelta


class HospitalOperation(models.Model):
    _name = 'hospital.operation'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Hospital Operation'
    _rec_name = 'doctor_id'
    _order = 'sequence, id'



    operation_name = fields.Char(string='Operation Name')
    doctor_id = fields.Many2one('res.users', string='Doctor')
    ref = fields.Char(string='Reference')
    reference_rec = fields.Reference(string='Reference Record',
                                     selection=[('hospital.patient', 'Patient'), ('hospital.appointment', 'Appointment')])
    sequence = fields.Integer(string='Sequence', default=10)

    @api.model
    def create(self, vals):
        vals['ref'] = self.env['ir.sequence'].next_by_code('hospital.operation')
        return super(HospitalOperation, self).create(vals)

    @api.model
    def name_create(self, name):
        return  self.create({'operation_name': name}).name_get()[0]

    def name_get(self):
        return [(rec.id, "[%s] %s" % (rec.ref, rec.operation_name)) for rec in self]
