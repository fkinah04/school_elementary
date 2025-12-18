from odoo import models, fields, api

class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'Student'
    _rec_name = 'name'

    name = fields.Char(required=True)
    student_id = fields.Char(string='Student ID', default='New', tracking=True)
    nis = fields.Char("NIS", required=True)
    gender = fields.Selection(
        [('male', 'Laki-laki'), ('female', 'Perempuan')],
        string="Jenis Kelamin",
        required=True
    )
    birth_date = fields.Date("Tanggal Lahir", required=True)
    classroom_ids = fields.Many2one('school.classroom', string="Kelas")
    parent_name = fields.Char(string="Wali", required=True)
    parent_number = fields.Char(string="No.Telp", required=True)
    address = fields.Text()

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('student_id') or vals['student_id'] == 'New':
                vals['student_id'] = self.env['ir.sequence'].next_by_code('school.student')
        return super().create(vals_list)