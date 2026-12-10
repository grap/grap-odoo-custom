# Copyright 2026-Today: GRAP (http://www.grap.coop)
# Copyright Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import _, api, models
from odoo.exceptions import UserError


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    def _compute_account_id(self):
        res = super()._compute_account_id()
        if self.env.context.get("account_move_line_check_account"):
            messages = []
            for i, line in enumerate(
                self.filtered(
                    lambda line: line.display_type == "product"
                    and line.move_id.is_invoice(True)
                ),
                start=1,
            ):
                if not line.account_id:
                    message = _(
                        "Invoice line # %(number)d - %(description)s",
                        number=i,
                        description=line.name,
                    )
                    if line.product_id and line.product_id.display_name != line.name:
                        message += _(
                            " (Product %(product_name)s)",
                            product_name=line.product_id.display_name,
                        )
                    messages.append(message)
            if messages:
                raise UserError(
                    _(
                        "Some accounts are missing."
                        " Please check the accounting configuration"
                        " of the following lines: \n\n- %s",
                        "\n- ".join(messages),
                    )
                )
        return res

    @api.model_create_multi
    def create(self, vals_list):
        return super(
            AccountMoveLine, self.with_context(account_move_line_check_account=True)
        ).create(vals_list)
