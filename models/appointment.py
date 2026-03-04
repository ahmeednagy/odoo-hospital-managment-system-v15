from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
import random

class HospitalAppointment(models.Model):
    _name = 'hospital.appointment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Hospital Appointment'
    _rec_name = 'patient_id'

    patient_id = fields.Many2one(comodel_name='hospital.patient', string='Patient') #ondelete='cascade' or 'set null' or 'restrict'
    ref_to_patient = fields.Char(related='patient_id.ref', string='Patient Reference')
    ref = fields.Char(string='Reference')
    gender = fields.Selection(related='patient_id.gender', string='Gender') #domain['|', ('gender', '=', 'female'), ('gender', '=', 'female')]
    appointment_time = fields.Datetime(string='Appointment Time', default=fields.Datetime.now)
    booking_date = fields.Date(string='Booking Date', default=fields.Date.context_today)
    prescription = fields.Html(string='Prescription')
    priority = fields.Selection([
        ('0', 'Normal'),
        ('1', 'Low'),
        ('2', 'High'),
        ('3', 'Very High')], string="Priority")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_consultation', 'In Consultation'),
        ('done', 'Done'),
        ('cancel', 'Cancelled'),], default='draft', required=True)
    doctor_id = fields.Many2one(comodel_name='res.users', string='Doctor')
    pharmacy_ids = fields.One2many('hospital.pharmacy', 'appointment_id', string='Pharmacy')
    hide_sales_price = fields.Boolean(string='Hide Sales Price')
    operation_id = fields.Many2one('hospital.operation', string='Operation')
    progress = fields.Integer(string='Progress', compute='_compute_progress')
    duration = fields.Float(string='Duration')
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    currency_id = fields.Many2one('res.currency', string='Currency', related='company_id.currency_id')

    @api.model
    def create(self, vals):
        vals['ref'] = self.env['ir.sequence'].next_by_code('hospital.appointment')
        res = super(HospitalAppointment, self).create(vals)

        sl_no = 0
        for line in res.pharmacy_ids:
            sl_no += 1
            lines.sl_no = sl_no
        return res

    def write(self):
        res = super(HospitalAppointment, self).write(vals)
        
        sl_no = 0
        for line in res.pharmacy_ids:
            sl_no += 1
            lines.sl_no = sl_no
            
        return res
        

    def unlink(self):
        for rec in self:
            if rec.state != 'draft':
                raise ValidationError(_('Only draft appointments can be deleted.'))
        return super(HospitalAppointment, self).unlink()


    def write(self, vals):
        print('vals==>', vals)
        # if not vals['ref'] and not vals.get('ref'):
        vals['ref'] = self.env['ir.sequence'].next_by_code('hospital.appointment')
        return super(HospitalAppointment, self).write(vals)


    @api.onchange('patient_id')
    def _onchange_patient_id(self):
        self.ref = self.patient_id.ref

    def action_set_in_consultation(self):
        rec = self.filtered(lambda r: r.state == 'draft')
        rec.write({'state': 'in_consultation'})


    def action_set_done(self):
        for rec in self:
            rec = self.filtered(lambda r: r.state == 'in_consultation')
            rec.write({'state': 'done'})
        return {
            'effect': {
                'fadeout': 'slow',
                'message': 'Done! Appointment has been completed successfully.',
                'type': 'rainbow_man',
            }
        }


    def action_set_cancel(self):
        action = self.env.ref('hospital_management_system.action_cancel_appointment').read()[0]
        return action

    def action_back_to_draft(self):
        for rec in self:
            rec.state = 'draft'

    @api.depends('state')
    def _compute_progress(self):
        for rec in self:
            if rec.state == 'draft':
                progress = random.randrange(0, 25)
            elif rec.state == 'in_consultation':
                progress = random.randrange(25, 99)
            elif rec.state == 'done':
                progress = 100
            else:
                progress = 0
            rec.progress = progress


    def action_share_whatsapp(self):
        if not self.patient_id.phone:
            raise ValidationError(_('Patient phone number is not available.'))
        message = 'Hello *%s*, your appointment (Ref: *%s*) is scheduled on *%s*.' % (self.patient_id.name, self.ref, self.appointment_time)
        whatsapp_url = "https://api.whatsapp.com/send?phone=%s&text=%s" % (self.patient_id.phone, message)

        self.message_post(body="WhatsApp message sent to patient.", subject="WhatsApp Notification")

        return {
                'type': 'ir.actions.act_url',
                'target': 'new',
                'url': whatsapp_url,
            }

    def action_notification(self):
        action = self.env.ref('hospital_management_system.action_hospital_patient')
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Click the link to view patient'),
                'message': '%s',
                'links': [{
                    'label': self.patient_id.name,
                    'url': f'#action={action.id}&id={self.patient_id.id}&model=hospital.patient',
                }],
                'sticky': False,
            }
        }

    # def action_redirect_to(self):
    #     self.ensure_one()
    #     return {
    #         'type': 'ir.actions.act_url',
    #         'target': 'self',
    #         'url': self.get_portal_url(),
    #         'url': 'http://www.odoo.com',
    #         'url': 'shop',
    #         'url': self.prescription,
    #     }






