from odoo import models, api


class PatientCard(models.AbstractModel):
    _name = 'report.om_hospital.report_patient'
    _description = 'Patient Card'

    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env['hospital.patient'].browse(docids[0])
        appointments = self.env['hospital.appointment'].search([('patient_id', '=', docids[0])])
        appointment_list = []
        for app in appointments:
            vals = {
                'ref': app.ref,
                'appointment_time': app.appointment_time,
                'booking_date': app.booking_date,
            }
            appointment_list.append(vals)
        return {
            'doc_model': 'hospital.patient',
            'data': data,
            'docs': docs,
            'appointment_list': appointment_list,

        }