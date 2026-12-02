

# -*- coding: utf-8 -*-
from contextlib import nullcontext

from odoo import api, fields, models,_

class HospitalPatientXlsx(models.AbstractModel):
    _name = 'report.om_hospital.report_patients_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, patients):
        sheet = workbook.add_worksheet('patients')

        bold = workbook.add_format({'bold': True})
        formate = workbook.add_format({'bold': True,'align':'center','bg_color':'yellow'})
        row = 0
        col = 0
        sheet.set_column('C:D', 10)

        for obj in patients:


            row+=1
            sheet.merge_range(row, col, row, col + 1, "ID Card", formate)

            # if obj.image:
            #     image_data = base64.b64decode(patient.image_1920)
            #     image_stream = BytesIO(image_data)
            #     sheet.insert_image(
            #         row, col + 1,
            #         "image.png",
            #         {
            #             'image_data': image_stream,
            #             'x_scale': 0.3,
            #             'y_scale': 0.3,
            #         }
            #     )
            #
            #     row += 5

            row+=1
            sheet.write(row,col, "Name", bold)
            sheet.write(row,col + 1, obj.name, bold)
            row+=1
            sheet.write(row,col, "Age", bold)
            sheet.write(row,col + 1, obj.age, bold)
            row+=1
            sheet.merge_range(row, col, row, col + 1, "date of birth", bold)
            sheet.write(row,col + 2, obj.date_of_birth, bold)
            row+=1
            sheet.write(row,col, "Email", bold)
            sheet.write(row,col + 1, obj.email, bold)
