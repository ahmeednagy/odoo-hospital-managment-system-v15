from idlelib.rpc import response_queue

from odoo import http
from odoo.http import request
from odoo.addons.website_sale.controllers.main import WebsiteSale




class Hospital(http.Controller):

    @http.route('/patient_webform', type='http', auth="user", website=True)
    def patient_webform(self, **kw):
        print('patient_webform===>')
        print('**kw===>', kw)
        doctor_id = request.env['res.users'].search([])
        return http.request.render('hospital_management_system.create_patient_web', {'doctor_id': doctor_id})



    @http.route('/create/webpatient', type='http', auth="user", website=True)
    def create_webpatient(self, **kw):
        print('create_webpatient===>')
        print('**kw', kw)
        request.env['hospital.patient'].create(kw)
        return http.request.render('hospital_management_system.patient_thanks', {})