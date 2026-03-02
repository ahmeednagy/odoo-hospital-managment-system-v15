from wsgiref import headers

from odoo import api, fields, models, _
from datetime import date
from dateutil.relativedelta import relativedelta
from odoo.exceptions import ValidationError
import requests

class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Hospital Patient'
    _order = 'id desc, name asc'

    name = fields.Char(string='Patient', tracking=True)
    ref = fields.Char(string='Reference')
    date_of_birth = fields.Date(string='Date of Birth')
    age = fields.Integer(string='Age', compute='_compute_age', inverse="_inverse_age", search="_search_age", tracking=True)
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string='Gender')
    active = fields.Boolean(string='Active', default=True)
    appointment_id = fields.Many2one(comodel_name='hospital.appointment', string='Appointment')
    image = fields.Image(string='Image')
    patient_tags_ids = fields.Many2many(comodel_name='hospital.patient.tag', string='Tags')
    appointment_count = fields.Integer(string='Appointment Count', compute='_compute_appointment_count', store=True)
    appointment_ids = fields.One2many(comodel_name='hospital.appointment', inverse_name='patient_id', string='Appointments')
    doctor_id = fields.Many2one(comodel_name='res.users', string='Doctor')
    parent = fields.Char(string='Parent')
    marital_status = fields.Selection([('single', 'Single'), ('married', 'Married')], string='Marital Status')
    partner_name = fields.Char(string='Partner Name')
    is_birthday = fields.Boolean(string='Is Birthday', compute='_compute_is_birthday')
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    website = fields.Char(string='website')


    def print_report_patient_card(self):
        # self.filter(lambda p: not p.appointment_ids).write({'active': False}) #Deactivate patients without appointments
        return self.env.ref('hospital_management_system.report_patient_card').report_action(self)



    @api.depends('appointment_ids')
    def _compute_appointment_count(self):
        """Another Way to compute appointment count using read_group() function"""
        appointment_group = self.env['hospital.appointment'].read_group(
            domain=[('patient_id', 'in', self.ids)],
            fields=['patient_id'],
            groupby=['patient_id']
        )

        for appointment in appointment_group:
            patient_id = appointment.get('patient_id')[0]
            patient_rec = self.browse(patient_id)
            patient_rec.appointment_count = appointment['patient_id_count']
            self -= patient_rec
        self.appointment_count = 0

        """Another Way to compute appointment count using len() function"""
        # for rec in self:
        #     rec.appointment_count = len(rec.appointment_ids)

        """Another Way to compute appointment count using search_count() function"""
        # for rec in self:
            # rec.appointment_count = self.env['hospital.appointment'].search_count([('patient_id', '=', rec.id)])



    @api.model
    def create(self, vals):
        if vals.get('ref', _('New')) == _('New'):
            vals['ref'] = self.env['ir.sequence'].next_by_code('hospital.patient') or _('New')
        result = super(HospitalPatient, self).create(vals)
        return result

    @api.depends('date_of_birth')
    def _compute_age(self):
        for rec in self:
            today = date.today()
            if rec.date_of_birth:
                # delta = relativedelta(today, rec.date_of_birth)
                # rec.age = delta.years
                rec.age = today.year - rec.date_of_birth.year
            else:
                rec.age = 0

    def _inverse_age(self):
        today = date.today()
        for rec in self:
            rec.date_of_birth = (today - relativedelta(years=rec.age)) if rec.age else False


    def _search_age(self, operator, value):
        today = date.today()
        date_of_birth = today - relativedelta(years=value)
        start_Of_year = date_of_birth.replace(day=1, month=1)
        end_Of_year = date_of_birth.replace(day=31, month=12)
        return [('date_of_birth', '>=', start_Of_year), ('date_of_birth', '<=', end_Of_year)]



    def name_get(self):
        """
            This works when creating an appointment and choosing a patient, where the reference and name
             of the patient are displayed together.
        """
        # patient_list = []
        # for rec in self:
        #     name = rec.ref + ' ' + rec.name
        #     patient_list.append((rec.id, name))
        # return patient_list

        """
            Clean code for this function
        """
        return [(rec.id, "[%s] %s" % (rec.ref, rec.name)) for rec in self]

    @api.constrains('date_of_birth')
    def _check_date_of_birth(self):
        for rec in self:
            if rec.date_of_birth and rec.date_of_birth > fields.Date.today():
                raise ValidationError(_("Date of Birth cannot be set in the future."))

    @api.ondelete(at_uninstall=False)
    def _check_appointments(self):
        records_with_appointments = self.filtered('appointment_ids')
        if records_with_appointments:
            names = ", ".join(records_with_appointments.mapped('name'))
            raise ValidationError(
                _("Cannot delete the following records because they have appointments:\n%s") % names)

    # def test_rainbow(self):
    #     return {
    #         'effect': {
    #             'fadeout': 'slow',
    #             'message': message,
    #             'type': 'rainbow_man',
    #         }
    #     }

    def action_edit(self):
        print('Edit Appointment')


    @api.depends('date_of_birth')
    def _compute_is_birthday(self):
        for rec in self:
            is_birthday = False
            if rec.date_of_birth:
                today = date.today()
                if today.day == rec.date_of_birth.day and today.month == rec.date_of_birth.month:
                    is_birthday = True
            rec.is_birthday = is_birthday

    def action_view_appointments(self):
        return {
            'name': _('Appointments'),
            'type': 'ir.actions.act_window',
            'res_model': 'hospital.appointment',
            'view_mode': 'tree,form,calendar,activity',
            'domain': [('patient_id', '=', self.id)],
            'context': {'default_patient_id': self.id},
            'target': 'current',
        }


    # def action_create_appointment(self):
    """
            Create Appointment from Patient Form View
    """
    #     self.ensure_one()
    #     return {
    #         "type": "ir.actions.act_window",
    #         "name": "Create Appointment",
    #         "res_model": "hospital.appointment",
    #         "view_mode": "form",
    #         "target": "current",
    #         "context": {
    #             "default_patient_id": self.id,
    #         },
    #     }


    def get_patients(self):
        #if send any data in body
        # payload = dict({
        #     '': ''
        # })
        payload = dict()
        # headers =
        # must be use try except to handle error
        try:
            response = requests.get('http://localhost:8069/v1/patients', data=payload)
            if response.status_code:
                print('success')
            else:
                print('fail')
        except Exception as error:
            # raise ValidationError(_('Could not get patients'))
            raise ValidationError(str(error))
        print(response)
        print(response.content)
        print(response.status_code)
