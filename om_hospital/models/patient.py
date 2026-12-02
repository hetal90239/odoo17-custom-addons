# -*- coding: utf-8 -*-
from contextlib import nullcontext

from odoo import api, fields, models,_
from odoo.exceptions import ValidationError


class HospitalPatient(models.Model):
    _name = "hospital.patient"
    _inherit = ['mail.thread']
    _description = "Patient Master"
    _order ="id asc"

    name = fields.Char(string="Name",required=True,tracking=True,translate=True)
    date_of_birth = fields.Date(string="Date of Birth",tracking=True)
    gender = fields.Selection(
        [('male','Male'),('female','Female')],
        string="Gender",tracking=True)
    age = fields.Integer(string="Age",tracking=True,copy=False)
    tag_ids = fields.Many2many('patient.tag','patient_tag_rel','patient_id','tag_id',string="Tags")
    appoinment_ids = fields.One2many('hospital.appoinment','patient_id',string="Appoinments")
    is_minor = fields.Boolean(string="Minor")
    is_guardian = fields.Char(string="Guardian")
    weight = fields.Float(string="Weight")
    appointment_ref = fields.Char(string="Reference", compute="_compute_ref")
    email = fields.Char(string="Email")

    def copy(self, default=None):
        print("successfully override ")
        if default is None:
            default = {}
        if not default.get('name'):
            default['name'] = _("%s (copy)" ,self.name)
        return super(HospitalPatient, self).copy(default)

    def action_print_report(self):
        return self.env.ref('om_hospital.report_patients_details').report_action(self)


    def action_print_report_card(self):
        return self.env.ref('om_hospital.report_patients_card').report_action(self)

    def _compute_ref(self):
        for rec in self:
            if rec.appoinment_ids:
                last = rec.appoinment_ids.sorted('id', reverse=True)[0]
                rec.appointment_ref = last.reference
            else:
                rec.appointment_ref = False

    def _compute_display_name(self):
        for rec in self:

            rec.display_name = f"{rec.name}"

    def name_get(self):
        # name get function for the model executes automatically
        res = []
        print("...context...",self.env.context)
        for rec in self:
            if not self.env.context.get("hide_code"):
             res.append((rec.id, rec.name or ''))
            else:
              res.append((rec.id, "%s - %s" % (rec.name, rec.appointment_ref)))
        return res

    @api.model
    def name_search(self, name='', args=None, operator='ilike', limit=100):
        if args is None:
            args = []
        domain = [
            # '|',
                  ('name', operator, name),
                  # ('appointment_ref', operator, name)
                  ]

        records = self.search(domain + args, limit=limit)
        return records.name_get()
    @api.ondelete(at_uninstall=False)
    def check_patient_appoinent(self):
        for rec in self:
                domain = [('patient_id', '=', rec.id)]
                appoinment = self.env['hospital.appoinment'].search(domain)
                if appoinment:
                    raise ValidationError(_("You cannot delete this patient now."
                                            "\n Appointment exits for this patient: %s" % rec.name))


    # def unlink(self):
    #     for rec in self:
    #         domain = [('patient_id','=',rec.id)]
    #         appoinment = self.env['hospital.appoinment'].search(domain)
    #         if appoinment:
    #             raise ValidationError(_("You cannot delete this patient now."
    #                                     "\n Appointment exits for this patient: %s"% rec.name))
    #     # we are perform anything here
    #
    #     return super().unlink()
