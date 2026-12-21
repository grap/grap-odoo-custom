# Copyright (C) 2026 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import models


class PosSession(models.Model):
    _inherit = "pos.session"

    def _create_account_move(self, *args, **kwargs):
        return super(
            PosSession, self.with_context(current_pos_session=self)
        )._create_account_move(*args, **kwargs)

    def _create_combine_account_payment(self, *args, **kwargs):
        return super(
            PosSession, self.with_context(from_create_combine_account_payment=True)
        )._create_combine_account_payment(*args, **kwargs)
