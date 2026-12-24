# Copyright (C) 2026 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import fields, models


class BaseDocumentLayout(models.TransientModel):
    _inherit = "base.document.layout"

    # Those following fields are required as a company to create invoice report
    street = fields.Char(related="company_id.street", readonly=True)
    street2 = fields.Char(related="company_id.street2", readonly=True)
    zip = fields.Char(related="company_id.zip", readonly=True)
    city = fields.Char(related="company_id.city", readonly=True)
    siret = fields.Char(related="company_id.siret", readonly=True)
    fiscal_company_id = fields.Many2one(
        related="company_id.fiscal_company_id", readonly=True
    )
    certifier_organization_id = fields.Many2one(
        related="company_id.certifier_organization_id", readonly=True
    )
