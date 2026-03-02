# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from datetime import date, timedelta
import datetime



class CancelAppointmentWizard(models.TransientModel):
    _name = 'cancel.appointment.wizard'
    _description = 'Cancel Appointment Wizard'

    @api.model
    def default_get(self, fields):
        res = super(CancelAppointmentWizard, self).default_get(fields)
        res['cancel_date'] = datetime.date.today()

        #Another Way To Get appointment by default
        if self.env.context.get('active_id'):
            res['appointment_id'] = self.env.context.get('active_id')

        return res

    appointment_id = fields.Many2one('hospital.appointment', string='Appointment')
    reason = fields.Text(string='Reason')
    cancel_date = fields.Date(string="Cancel Date")



    def action_cancel(self):
        cancel_date = self.env['ir.config_parameter'].sudo().get_param('hospital_management_system.cancel_date')
        allowed_date = self.appointment_id.booking_date - timedelta(days=int(cancel_date))
        if allowed_date < date.today():
            raise ValidationError(_("You cannot cancel this appointment as the allowed cancellation date has passed."))

        # if self.appointment_id.booking_date == fields.Date.today():
        #     raise ValidationError(_("You cannot cancel an appointment on the same day it is booked."))

        self.appointment_id.write({'state': 'cancel'})
        return {
            'type': 'ir.actions.act_window',
            'view_mode': 'form',
            'res_model': 'cancel.appointment.wizard',
            'target': 'new',
            'res_id': self.id,
        }
        # return {
        #     'type': 'ir.actions.client',
        #     'tag': 'reload',
        # }





