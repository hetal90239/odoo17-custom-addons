from odoo import api, fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    appointment_id = fields.Many2one('hospital.appoinment',String="Appointment")