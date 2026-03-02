from odoo import models, api


class AppointmentReport(models.AbstractModel):
    _name = 'report.om_hospital.report_appointment'
    _description = 'Appointment Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        if data['form']['patient_id'][0]:
            appointments = self.env['hospital.appointment'].search([('patient_id', '=', data['form']['patient_id'][0])])
        else:
            appointments = self.env['hospital.appointment'].search()
        # appointment_list = []
        # for app in appointments:
        #     vals = {
        #         'ref': app.ref,
        #         'appointment_time': app.appointment_time,
        #         'booking_date': app.booking_date,
        #     }
        #     appointment_list.append(vals)
        return {
            'doc_model': 'hospital.patient',
            'docs': appointments,
        }