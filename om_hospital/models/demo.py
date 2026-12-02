from odoo import models, fields

class HospitalPatient(models.Model):
    _name = "hospital.patient1"
    _description = "Patient"
    _inherit = ['mail.thread']


    name = fields.Char(string="Name")
    date_of_birth = fields.Date(string="Date of Birth")
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ], string="Gender")

    def _get_sample_data(self):
        return [
            {
                'name': 'Demo Patient 1',
                'date_of_birth': '2000-01-01',
                'gender': 'male',
            },
            {
                'name': 'Demo Patient 2',
                'date_of_birth': '1998-05-12',
                'gender': 'female',
            },
            {
                'name': 'Demo Patient 3',
                'date_of_birth': '1995-08-20',
                'gender': 'male',
            },
        ]
