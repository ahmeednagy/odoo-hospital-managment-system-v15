from odoo import api, fields, models, _


class HospitalPatientTag(models.Model):
    _name = 'hospital.patient.tag'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Hospital Patient Tag'

    name = fields.Char(string='Name', tracking=True)
    active = fields.Boolean(default=True)
    color = fields.Integer(string='Color', tracking=True)
    color2 = fields.Char(string='Color2', tracking=True)
    sequence = fields.Integer(string='Sequence', tracking=True)

    @api.returns('self', lambda value: value.id)
    def copy(self, default=None):
        default = dict(default or {})
        if 'name' not in default:
            default['name'] = _("%s (Copy)") % self.name
            default['sequence'] = 11
        return super(HospitalPatientTag, self).copy(default=default)

    _sql_constraints = [
        ('nam_uniq', 'unique (name,active)', 'The name of the patient tag must be unique !'),
        ('sequence_check', 'check (sequence > 0)', 'sequence must be non zero positive number!'),
    ]


