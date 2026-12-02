# -*- coding: utf-8 -*-
from contextlib import nullcontext

from geoip2.records import Record
from odoo import api, fields, models
from win32pdhutil import browse


class HospitalAppoinment(models.Model):
    _name = "hospital.appoinment"

    _inherit = ['mail.thread']
    _description = "Hospital Appoinment"
    _rec_name = "patient_id"
    _rec_names_search = ['reference', 'patient_id']
    _order ="reference asc"
    reference = fields.Char(string="Reference",default="new")
    patient_id = fields.Many2one("hospital.patient",string="patient",required=False,ondelete="restrict")
    patient_name_id = fields.Many2one("hospital.patient",string="patient name",required=False,ondelete="restrict")
    age = fields.Integer(related='patient_id.age', string="Age", store=True)

    date_appoinment = fields.Date(string="Date Appoinment")
    note=fields.Text(string="Note")
    state = fields.Selection([
        ('draft','Draft'),('confired','Confired'),('ongoing','Ongoing'),('done','Done'),('cancel','Cancelled')
    ],default="draft",tracking=True)
    appoinment_lines_ids = fields.One2many('hospital.appoinment.lines','appoinment_id',string="Appoinment Lines")
    total_qty = fields.Float(compute='_compute_total_qty',string="Total Quantity", store=True)
    date_of_birth = fields.Date(string="DOB",related="patient_id.date_of_birth", store=True ,
                                groups="om_hospital.group_hospital_doctors")

    def copy(self, default=None):
        if default is None:
            default = {}
        if not default.get('note'):
            default['note'] = "Copied Record"
        return super(HospitalAppoinment, self).copy(default)


    # def action_url(self):
    #     return {
    #         'type': 'ir.actions.act_url',
    #         'target': 'new',
    #         'url': "https://apps.odoo.com/apps",
    #     }


    def action_url(self):
        module_name='apps'
        return {
            'type': 'ir.actions.act_url',
            'target': 'new',
            'url': "https://apps.odoo.com/%s/" % module_name,
        }
        # def action_url(self):
        # module_name='apps'
        # return {
        #     'type': 'ir.actions.act_url',
        #     'target': 'new',
        #     'url': "https://apps.odoo.com/%s/"% self.prescription,
        # }

    @api.model_create_multi
    def create(self, vals):
        print("odoo mates",vals)
        for valu in vals:
            if not valu.get('reference') or valu['reference'] == "new":
                valu['reference'] = self.env['ir.sequence'].next_by_code('hospital.appoinment')


        result = super().create(vals)
        return  result

    @api.depends('appoinment_lines_ids','appoinment_lines_ids.qty')
    def _compute_total_qty(self):
        for rec in self:
            # total_qty = 0
            # print(rec.appoinment_lines_ids)
            # for line in rec.appoinment_lines_ids:
            #     print( "show line qty",line.qty)
            #     total_qty += line.qty
            rec.total_qty =sum(rec.appoinment_lines_ids.mapped('qty'))

    def _compute_display_name(self):
        for rec in self:
            rec.display_name =f"[{rec.reference}],{rec.patient_id.name}"

    @api.model
    def default_get(self, fields):
        res = super(HospitalAppoinment, self).default_get(fields)
        print("test.....")
        res['patient_id'] = 3

        res['note'] = "ADD Appointment"
        return res

    def send_email_template(self):
        self.env.ref("om_hospital.email_template_patient").send_mail(self.id,force_send=True)

    def test_recodest(self):
        for record in self:
            print("odoo ORM: Record Set Operation")
            # patners = self.env['res.partner'].search([])
            # print("patners....",patners.mapped('mobile'))
            # print("ShortedPatners....",patners.sorted(lambda x: x.write_date,reverse=True))
            # # print("FilteredPatners....",patners.filtered(lambda x:x.custmoers)
    def action_confirm(self):
        for record in self:
             patients = self.env['hospital.patient'].search([("id","=",1)])
             print("patients_name:",patients.name)
             print("patients_age:",patients.age)
             print("Display_name:",patients.name_get())
             # patients = self.env['hospital.patient'].search([])
             # print("patient...",patients)
             # search with and operstion
             patients_female = self.env['hospital.patient'].search([('gender','=','female'),
                                                                    ('age','>=',30)])
             # print("female patient age above 30...",patients_female)
             # search with or operastion
             patients_female_or = self.env['hospital.patient'].search(['|',('gender','=','female'),
                                                                    ('age','>=',30)])
             # print("female patient",patients_female_or)

             # patients_male = self.env['hospital.patient'].search([('gender','=','male'),
             #                                                       ('age','>=',30)])
             # print("male patient age above 30...",patients_male)

             # odoo search count
             # patient_count = self.env['hospital.patient'].search_count([])
             # print("patient_count...",patient_count)
             # patients_female = self.env['hospital.patient'].search_count([('gender', '=', 'female'),
             #                                                   ('age', '>=', 30)])
             # print("female patient age above 30 count...",patients_female)

            # ref in odoo
            #  om_patient= self.env.ref('__custom__.patient_sam')
            #  print("om_patient",om_patient.id)
             # browse
             # browse_result = self.env['hospital.patient'].browse([2, 1])
             # print("browse_result",browse_result)
             # existing
             # if browse_result.exists():
             #     print("existing")
             # else:
             #     print("nooooooooo")
             # vals={
             #     "name":"Odoo Erp",
             #     "age":25,
             #     "gender":"female",
             # }
             # created_record = self.env['hospital.patient'].create(vals)
             # print("created_record",created_record.id)
             # record_to_update = self.env['hospital.patient'].browse(5)
             # if record_to_update.exists():
             #     vals ={
             #         "date_of_birth":"2026-03-28"
             # }
             # record_to_update.write(vals)
             # record_to_copy =self.env["hospital.patient"].browse(3)
             # record_to_copy.copy()

             # record_to_copy =self.env["hospital.patient"].browse(8)
             # record_to_copy.unlink()

             record.state = "confired"


    def action_ongoing(self):
        for record in self:
          record.state = "ongoing"

    def action_done(self):
        for record in self:
          record.state = "done"

    def action_cancel(self):
        for record in self:
          record.state = "cancel"




class HospitalAppoinmentLines(models.Model):
    _name = 'hospital.appoinment.lines'
    _description = 'Hospital Appoinment Lines'

    appoinment_id = fields.Many2one('hospital.appoinment',string="Appoinment")
    product_id = fields.Many2one('product.product',string="Product", required=True)
    qty = fields.Float(string="Quantity")




