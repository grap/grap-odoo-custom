# Copyright 2026-Today: GRAP (http://www.grap.coop)
# Copyright Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo.exceptions import UserError
from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged("post_install", "-at_install")
class TestModule(AccountTestInvoicingCommon):
    def test_correct_configuration(self):
        self._create_invoice(move_type="out_invoice", invoice_amount=100, taxes=[])

    def test_incorrect_configuration(self):
        sale_journal = self.env["account.journal"].search(
            [("type", "=", "sale"), ("company_id", "=", self.env.company.id)]
        )
        sale_journal.default_account_id = False
        with self.assertRaises(UserError):
            self._create_invoice(move_type="out_invoice", invoice_amount=100, taxes=[])
