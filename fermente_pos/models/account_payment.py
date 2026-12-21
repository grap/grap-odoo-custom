# Copyright (C) 2026 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import api, models


class account_payment(models.Model):
    _inherit = "account.payment"

    @api.model_create_multi
    def create(self, vals_list):
        if self.env.context.get("from_create_combine_account_payment"):
            for vals in vals_list:
                # Replace 'Combine %s POS payments from %s'
                # defined in Odoo point_of_sale pos_session file
                # function: _create_combine_account_payment()
                vals["ref"] = self.env.context["current_pos_session"].name
        return super().create(vals_list)
