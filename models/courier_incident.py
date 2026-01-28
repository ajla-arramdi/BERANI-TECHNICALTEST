from odoo import models, fields, api
from odoo.exceptions import ValidationError


# =====================================
# STUB MODELS (BIAR MANY2ONE TIDAK ERROR)
# =====================================
class CourierCustomer(models.Model):
    _name = 'courier.customer'
    _description = 'Courier Customer'

    name = fields.Char(string='Nama Pelanggan', required=True)


class CourierShipment(models.Model):
    _name = 'courier.shipment'
    _description = 'Courier Shipment'

    name = fields.Char(string='No. Resi', required=True)
    customer_id = fields.Many2one('courier.customer', string='Pelanggan')


# =====================================
# MAIN MODEL: courier.incident
# =====================================
class CourierIncident(models.Model):
    _name = 'courier.incident'
    _description = 'Courier Incident Log'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'incident_datetime desc'

    name = fields.Char(
        string='Judul Insiden',
        required=True,
        tracking=True
    )

    customer_id = fields.Many2one(
        'courier.customer',
        string='Pelanggan',
        required=True,
        tracking=True
    )

    shipment_id = fields.Many2one(
        'courier.shipment',
        string='No. Resi',
        tracking=True
    )

    incident_type = fields.Selection(
        [
            ('health', 'Health'),
            ('lost_item', 'Lost Item'),
            ('delay', 'Delay'),
            ('other', 'Other'),
        ],
        string='Tipe',
        default='other',
        required=True,
        tracking=True
    )

    incident_datetime = fields.Datetime(
        string='Waktu',
        default=fields.Datetime.now,
        required=True,
        tracking=True
    )

    severity = fields.Selection(
        [
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High'),
        ],
        string='Urgensi',
        default='low',
        required=True,
        tracking=True
    )

    description = fields.Text(string='Kronologi')

    followup_note = fields.Text(string='Catatan Tindak Lanjut')

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('followup', 'Follow-up'),
            ('done', 'Done'),
        ],
        string='Status',
        default='draft',
        tracking=True
    )

    resolved_at = fields.Datetime(
        string='Selesai Pada',
        readonly=True
    )

    # ========================
    # AUTO ISI CUSTOMER DARI RESI
    # ========================
    @api.onchange('shipment_id')
    def _onchange_shipment_id(self):
        if self.shipment_id and self.shipment_id.customer_id:
            self.customer_id = self.shipment_id.customer_id

    # ========================
    # ACTION BUTTONS
    # ========================
    def action_mark_followup(self):
        for rec in self:
            rec.state = 'followup'

    def action_resolve(self):
        for rec in self:
            if not rec.followup_note:
                raise ValidationError("Catatan tindak lanjut wajib diisi sebelum menyelesaikan insiden.")
            rec.state = 'done'
            rec.resolved_at = fields.Datetime.now()
