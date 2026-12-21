# Copyright (C) 2026 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import api, models


class AccountBankStatementLine(models.Model):
    _inherit = "account.bank.statement.line"

    @api.model_create_multi
    def create(self, vals_list):
        if self.env.context.get("from_create_cash_statement_lines_and_cash_move_lines"):
            for vals in vals_list:
                vals["ref"] = vals.get(
                    "ref", self.env.context["current_pos_session"].name
                )
        return super().create(vals_list)
