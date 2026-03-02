# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from datetime import date, timedelta
import datetime



class CreateAppointmentWizard(models.TransientModel):
    _name = 'create.appointment.wizard'
    _description = 'Create Appointment Wizard'

    patient_id = fields.Many2one('hospital.patient', string='Patient')
    appointment_date = fields.Date(string='Appointment Date', default=fields.Date.today)


    def print_report_create_appointment(self):
        data = {
            'model': 'create.appointment.wizard',
            'form': self.read()[0],
        }
        # if data['form']['patient_id']:
        #     selected_patient = data['form']['patient_id'][0]
        #     appointments = self.env['hospital.appointment'].search([('patient_id', '=', selected_patient)])
        # else:
        #     appointments = self.env['hospital.appointment'].search([])
        # appointments_list = []
        # for app in appointments:
        #     vals = {
        #         'patient_name': app.patient_id.name,
        #         'appointment_date': app.booking_date,
        #     }
        #     appointments_list.append(vals)
        # data['appointments'] = appointments_list
        return self.env.ref('hospital_management_system.report_appointment').report_action(self, data=data)


    def delete_patient(self):
        for rec in self:
            rec.unlink()

    def create_patient(self):
        vals = {
            'patient_id': self.patient_id.id,
            'booking_date': self.appointment_date,
        }
        self.patient_id.message_post(body=_("Appointment Created for patient %s on %s" % (self.patient_id.name, self.appointment_date)))
        self.env['hospital.appointment'].create(vals)
        return {'type': 'ir.actions.act_window_close'}