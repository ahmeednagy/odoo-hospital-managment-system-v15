from odoo import models, fields, api


class ResGroups(models.Model):
    _inherit = 'res.groups'

    @api.model
    def get_application_groups(self, domain):
        group_account_user = self.env.ref('account.group_account_user').id
        return super(ResGroups, self).get_application_groups(domain + [('id', '!=', group_account_user.id)])


