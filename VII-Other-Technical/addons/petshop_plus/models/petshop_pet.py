import logging

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

class PetshopPetPlus(models.Model):
    _inherit = 'petshop.pet'   # same name = extend in-place, same DB table

    # EXERCISE (Mail 1): tracking=True logs value changes of this field in the chatter
    is_vaccinated = fields.Boolean('Vaccinated', default=False, tracking=True)
    vaccine_note  = fields.Char('Vaccine Note', default='')

    @api.onchange('is_vaccinated')
    def _onchange_is_vaccinated(self):
        if self.is_vaccinated:
            self.vaccine_note = 'All vaccine doses completed.'
        else:
            self.vaccine_note = 'Not vaccinated — please schedule an appointment.'

    @api.model_create_multi
    def create(self, vals_list):
        """EXERCISE (Mail 2): auto-send the welcome email for each new pet.
        The template's email_to falls back to the creating user when the pet
        has no owner with an address; _send() does not raise on SMTP errors,
        so a missing mail server only queues the mail as failed."""
        records = super().create(vals_list)
        template = self.env.ref('petshop_plus.email_template_pet_welcome', raise_if_not_found=False)
        if template:
            for record in records:
                email_values = {}
                email_values['email_to'] = self.env.user.email
                template.send_mail(record.id, force_send=True, email_values=email_values)
        return records

    def action_open_cage_detail(self):
        self.ensure_one()
        if not self.cage_id:
            raise ValidationError(_('Cage not found!'))
        return {
            'res_model': self.env["petshop.cage"]._name,
            'type': 'ir.actions.act_window',
            'views': [[False, 'form']],
            'res_id': self.cage_id.id,
        }

    @api.model
    def cron_count_alive_pets(self):
        """EXERCISE (Scheduled Action 1): hourly cron that counts the alive
        pets and only writes an info log. Called by the cron record in
        data/cron_count_alive_pets.xml via model.cron_count_alive_pets()."""
        alive_count = self.search_count([('is_alive', '=', True)])
        _logger.info("Petshop cron: alive pets count = %d", alive_count)
        return True
