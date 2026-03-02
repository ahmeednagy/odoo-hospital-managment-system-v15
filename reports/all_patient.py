from odoo import models, api


class AllPatientReport(models.AbstractModel):
    _name = 'report.om_hospital.report_cancel'
    _description = 'All Patient Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        domain = []
        reason = data.get('form_data').get('reason')
        cancel_date = data.get('form_data').get('cancel_date')
        if reason:
            domain += [('reason', '=', reason)]
        if cancel_date != 0:
            domain += [('cancel_date', '=', cancel_date)]
        docs = self.env['hospital.patient'].search(domain)
        return {
            'docs': docs,
        }