# -*- coding: utf-8 -*-
from contextlib import nullcontext


from odoo import api, fields, models,_


class CreateAppointmentWizard(models.TransientModel):
    _name = 'create.appointment.wizard'
    _description = "Create Appointment Wizard"

    date_appoinment = fields.Date(string="Date Appoinment")
    patient_id = fields.Many2one("hospital.patient",string="patient",required=True)

    def action_Appointment(self):
       vals={
           "patient_id": self.patient_id.id,
           "date_appoinment": self.date_appoinment,

       }
       appointment_rec = self.env['hospital.appoinment'].create(vals)
       print("appointment",appointment_rec.id)
       return {
           "name": ('appointment'),
           "type": "ir.actions.act_window",
           "view_mode": "form",
           "res_model": "hospital.appoinment",
           "res_id": appointment_rec.id,
       }

    def action_view_appointment(self):
        # method1
        # action = self.env.ref('om_hospital.action_hospital_appoinment').read()[0]
        # action['domain'] =[('patient_id', '=', self.patient_id.id)]
        # return action
        # method 2
        return {
            "name": ('appointment'),
            "type": "ir.actions.act_window",
            "res_model": "hospital.appoinment",
            "view_type": "form",
            "domain":[('patient_id', '=', self.patient_id.id)],
            "view_mode":"tree,form",
            "target":"current",

        }



