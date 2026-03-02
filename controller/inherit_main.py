from odoo import http
from odoo.http import request
from odoo.addons.website_sale.controllers.main import WebsiteSale


class WebsiteSaleInherit(http.Controller):

    #To inherit the shop page
    @http.route([
        '''/shop''',
        '''/shop/page/<int:page>''',
        '''/shop/category/<model("product.public.category"):category>''',
        '''/shop/category/<model("product.public.category"):category>/page/<int:page>'''
    ], type='http', auth="public", website=True, sitemap=sitemap_shop)
    def shop(self, page=0, category=None, search='', min_price=0.0, max_price=0.0, ppg=False, **post):

        res = super(WebsiteSaleInherit, self).shop(page, category, search, min_price, max_price, ppg, **post)

        print('res===>', res.qcontext) # qcontext is a dictionary that contains the context of the template

        return res