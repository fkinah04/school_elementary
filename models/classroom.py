from odoo import models, fields, api

class SchoolClassroom(models.Model):
    _name = 'school.classroom'
    _description = 'Classroom'
    rec_name = 'name'

    name = fields.Char(string='Classroom Name')
    classroom_id = fields.Char(string='Classroom ID')
    student_ids = fields.Many2many('school.student', string="Siswa")
    subject_ids = fields.Many2many('school.subject', string="Siswa")
    academic_year = fields.Char("Tahun Akademik")
    term = fields.Selection(
        [('ganjil', 'Ganjil'), ('genap', 'Genap')],
        string="Semester",
        required=True
    )
    teacher_name = fields.Char(string="Teacher Name")
    display_name = fields.Char(compute='_compute_display_name', string="Display Name")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('classroom_id') or vals['classroom_id'] == 'New':
                vals['classroom_id'] = self.env['ir.sequence'].next_by_code('school.classroom')
        return super().create(vals_list)

    def _compute_display_name(self):
        for rec in self:
            term = dict(self._fields['term'].selection).get(rec.term)
            rec.display_name = f"{rec.name} - {rec.academic_year} ({term})"