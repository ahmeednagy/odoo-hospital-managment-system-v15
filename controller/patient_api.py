from odoo import http
from odoo.http import request
import json
from urllib.parse import parse_qs
import math


def valid_response(data, pagination_info, status):
    response_body = {
        'message': 'success',
        'data': data,
    }
    if pagination_info:
        response_body['pagination_info'] = pagination_info
    return request.make_json_response(response_body, status=status)


def invalid_response(error, status):
    response_body = {
        'error': error,
    }
    return request.make_json_response(response_body, status=status)

class PatientApi(http.Controller):

    @http.route('/api/omar', type='http', auth="public", methods=['POST'], csrf=False)
    def omar(self, **post):
        print('omar')

    @http.route('/v1/omar', methods=['POST'], type='json', auth='none', csrf=False)
    def post_patient(self):
        print('ssssssss')
        # args = request.httprequest.data.decode()
        # vals = json.loads(args)
        vals = request.params
        if not vals.get('name'):
            return invalid_response(
                'patient name is required', status=400
            )
        try:
            res = request.env['hospital.patient'].sudo().create(vals)
            if res:
                return valid_response({
                    'id': res.id,
                    'name': res.name,
                }, status=201)
        except Exception as error:
            return  invalid_response('patient is already exist', status=400)

    @http.route('/v1/patient/json', methods=['POST'], type='json', auth='none', csrf=False)
    def post_patient_json(self):
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        res = request.env['hospital.patient'].sudo().create(vals)
        if res:
            return {
                'message': 'Patient created'
            }

    # UPDATE
    @http.route('/v1/patient/<int:patient_id>', methods=['PUT'], type='http', auth='none', csrf=False)
    def update_patient(self, patient_id):
        patient = request.env['hospital.patient'].sudo().search([('id', '=', patient_id)])
        if not patient:
            return request.make_response(
                json.dumps({'message': 'Patient Id Not Found!'}),
                headers=[('Content-Type', 'application/json')],
                status=400
            )
        try:
            args = request.httprequest.data.decode()
            vals = json.loads(args)
            patient.write(vals)
            return request.make_response(
                json.dumps({'message': 'Patient is updated', 'id': patient.id}),
                headers=[('Content-Type', 'application/json')],
                status=201
            )
        except Exception as error:
            return request.make_response(
                json.dumps({'message': str(error)}),
                headers=[('Content-Type', 'application/json')],
                status=400
            )

    @http.route('/v1/patient/<int:patient_id>', methods=['GET'], type='http', auth='none', csrf=False)
    def get_patient(self, patient_id):
        try:
            patient = request.env['hospital.patient'].sudo().search([('id', '=', patient_id)])
            if not patient:
                return request.make_response(
                    json.dumps({'message': 'Patient Id Not Found!'}),
                    headers=[('Content-Type', 'application/json')],
                    status=400
                )
            return request.make_response(
                json.dumps({'id': patient.id, 'name': patient.name}),
                headers=[('Content-Type', 'application/json')],
                status=200
            )
        except Exception as error:
            return request.make_response(
                json.dumps({'message': str(error)}),
                headers=[('Content-Type', 'application/json')],
                status=400
            )

    @http.route('/v1/patients', methods=['GET'], type='http', auth='none', csrf=False)
    def get_all_patient(self, patient_id):
        try:
            params = parse_qs(request.httprequest.data.decode())
            patient_domain = []
            page = offset = None
            limit = 5
            if params:
                if params.get('page'):
                    page = int(params.get('page')[0])
                if params.get('limit'):
                    limit = int(params.get('limit')[0])

            if page:
                offset = (page * limit) - 1

            if params.get('state'):
                patient_domain += [('state', '=', params.get('state')[0])]

            patient_ids = request.env['hospital.patient'].sudo().search(patient_domain, offset=offset, limit=limit, order='id desc')
            patient_count_ids = request.env['hospital.patient'].sudo().search_count(patient_domain)
            if not patient_ids:
                return request.make_response(
                    json.dumps({'message': 'Patient Ids Not Found!'}),
                    headers=[('Content-Type', 'application/json')],
                    status=400
                )
            return valid_response([{
                'id': patient.id,
                'name': patient.name
            } for patient in patient_ids],
                pagination_info={
                    'page': page,
                    'limit': limit,
                    'total_page': math.ceil(patient_count_ids / limit) if limit else 1,
                    'count_rec': patient_count_ids
                }, status=200)

        except Exception as error:
            return request.make_response(
                json.dumps({'message': str(error)}),
                headers=[('Content-Type', 'application/json')],
                status=400
            )

    @http.route('/v1/patient/<int:patient_id>', methods=['DELETE'], type='http', auth='none', csrf=False)
    def delete_patient(self, patient_id):
        try:
            patient = request.env['hospital.patient'].sudo().search([('id', '=', patient_id)])
            if not patient:
                return request.make_response(
                    json.dumps({'message': 'Patient Id Not Found!'}),
                    headers=[('Content-Type', 'application/json')],
                    status=400
                )
            patient_name = patient.name
            patient_id_val = patient.id
            patient.unlink()
            return request.make_response(
                json.dumps({'message': 'Patient deleted', 'id': patient_id_val, 'name': patient_name}),
                headers=[('Content-Type', 'application/json')],
                status=200
            )
        except Exception as error:
            return request.make_response(
                json.dumps({'message': str(error)}),
                headers=[('Content-Type', 'application/json')],
                status=400
            )