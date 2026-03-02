from odoo.addons.portal.controllers.portal import CustomerPortal, pager
from odoo.http import request
from odoo import http
from odoo.tools import groupby as groupbylem
from operator import itemgetter
from odoo import _


class AppointmentPortal(CustomerPortal):

    def _prepare_home_portal_values(self, counters):
        rtn = super(AppointmentPortal, self)._prepare_home_portal_values(counters)
        rtn['patient_appointment_count'] = request.env['hospital.appointment'].search_count([])
        return rtn


    @http.route(['/create/patient',], type='http', method="['POST', 'GET']", auth="user", website=True)
    def crate_patient(self, **kw):
        patient_list = request.env['hospital.patient'].search([])

        vals = {'patients': patient_list, 'page_name': 'create_patient', 'kw': kw, 'form_submitted': False}

        if request.httprequest.method == 'POST':
            vals['form_submitted'] = True

            error_list = []
            if not kw.get('name'):
                error_list.append('name is required')
            if not kw.get('email'):
                error_list.append('email is required')
            if not kw.get('phone'):
                error_list.append('phone is required')
            if not kw.get('age'):
                error_list.append('age is required')
            if not kw.get('gender'):
                error_list.append('gender is required')
            print('error_list ===>', error_list)  # ← ضيف السطر ده

            if not error_list:
                request.env['hospital.patient'].create({'name': kw.get('name'),
                                                        'email': kw.get('email'),
                                                        'phone': kw.get('phone'),
                                                        'age': kw.get('age'),
                                                        'gender': kw.get('gender')})
                success = 'Patient Created Successfully'
                vals['success'] = success
                return request.redirect('/my/patients')
            else:
                vals['error_list'] = error_list



        return request.render("hospital_management_system.create_patient", vals)


    @http.route(['/my/patients', '/my/patients/page/<int:page>'], type='http', auth="user", website=True)
    def patient_list_view(self, page=1, sortby='id', search="", search_in="All", groupby='none', **kw):

        if not groupby:
            groupby = 'none'

        sorted_list = {
            'id': {'label': 'ID Desc', 'order': 'id desc'},
            'name': {'label': 'Name', 'order': 'name'},
        }

        search_list = {
            'All': {'label': 'All', 'input': 'All', 'domain':[]},
            'Name': {'label': 'Name', 'input': 'Name', 'domain':[('name', 'ilike', search)]},
            'Age': {'label': 'Age', 'input': 'Age', 'domain':[('age', 'ilike', search)]},
        }

        groupby_list = {
            'none': {'label': _('None'), 'input': 'none', 'order':1},
            'gender': {'label': _('Gender'), 'input': 'gender', 'order':1},
            'appointment_id': {'label': _('Appointment'), 'input': 'appointment_id', 'order':1},
        }

        patient_group_by = groupby_list.get(groupby, {})
        if groupby in {'gender', 'appointment_id'}:
            patient_group_by = patient_group_by.get('input')
        else:
            patient_group_by = ''

        search_domain = search_list[search_in]['domain']
        print('search===>', search)
        print('search_in===>', search_in)
        print('search_domain===>', search_domain)


        default_order_by = sorted_list[sortby]['order']
        patient_obj = request.env['hospital.patient']

        total_patients = patient_obj.search_count(search_domain)
        patient_url = '/my/patients'
        page_details = pager(url=patient_url,
                             total=total_patients,
                             page=page,
                             step=10,
                             url_args={'sortby': sortby, 'search_in': search_in, 'search': search, 'groupby':groupby},
                             )
        print('page_details===>', page_details)

        patients = patient_obj.search([], limit=10, order=default_order_by, offset=page_details['offset'])

        if patient_group_by:
            patient_group_list = [{patient_group_by: k, 'patients': patient_obj.concat(*g)} for k, g in groupbylem(patients, itemgetter(patient_group_by))]
        else:
            patient_group_list = [{'patients': patients}]
        print('patient_group_list==>', patient_group_list)

        for patient in patients:
            patient.appointment_count = request.env['hospital.appointment'].search_count([
                ('patient_id', '=', patient.id)
            ])

        vals = {
            # 'patient': patients,
            'group_patient': patient_group_list,
            'page_name': 'hospital_patient_list',
            'pager':page_details,
            'default_url': patient_url,
            'groupby': groupby,
            'sortby': sortby,
            'searchbar_sortings': sorted_list,
            'searchbar_groupby': groupby_list,
            'search_in': search_in,
            'searchbar_inputs': search_list,
            'search': search,
        }

        return request.render("hospital_management_system.patient_list_view_portal", vals)


    @http.route(['/my/patients/<model("hospital.patient"):patient_id>'], type='http', auth="user", website=True)
    def patient_form_view(self, patient_id, **kw):
        vals = {
            'patient': patient_id,
            'page_name': 'hospital_patient_form'
        }

        patient_records = request.env['hospital.patient'].search([])
        patient_ids = patient_records.ids
        patient_index = patient_ids.index(patient_id.id)
        if patient_index != 0 and patient_ids[patient_index - 1]:
            vals['prev_record'] = '/my/patients/{}'.format(patient_ids[patient_index - 1])
        if patient_index < len(patient_ids) - 1 and patient_ids[patient_index + 1]:
            vals['next_record'] = '/my/patients/{}'.format(patient_ids[patient_index + 1])


        return request.render("hospital_management_system.patient_form_view_portal", vals)




    # @http.route('/my/patients/print/<model("hospital.patient"):patient_id>', type='http', auth="user", website=True)
    # def patientReportPrint(self, patient_id, **kw):
    #     return self._show_report(model=patient_id, report_type='pdf', report_ref='',
    #                              download=True)
    #After Add Route to report in portal must be added this function in model.py for display patient name or static name in url
    #def _get_report_base_filename(self):
    #return self.name
    #return "PatientReport"





