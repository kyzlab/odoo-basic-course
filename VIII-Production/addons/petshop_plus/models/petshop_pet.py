import logging

from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError

_logger = logging.getLogger(__name__)

class PetshopPetPlus(models.Model):
    _inherit = 'petshop.pet'   # same name = extend in-place, same DB table

    # EXERCISE (Mail 1): tracking=True logs value changes of this field in the chatter
    is_vaccinated = fields.Boolean('Vaccinated', default=False, tracking=True)
    vaccine_note  = fields.Char('Vaccine Note', default='')
    introduction = fields.Html(translate=True)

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

    # ---------------------------------------------------------------
    # | EXERCISE (System Parameters)
    # ---------------------------------------------------------------
    @api.constrains('cage_id')
    def _check_max_pets_per_cage(self):
        """EXERCISE (System Parameters 1): a petshop.cage must not hold more
        pets than the petshop.max_pets_per_cage system parameter allows.

        The constraint lives on petshop.pet.cage_id because
        @api.constrains('pet_ids') on the cage model never fires: a pet
        assigned through any path ends up as a write to pet.cage_id, so
        this single trigger point covers both the pet form and the cage
        form's one2many list."""
        max_pets = int(self.env['ir.config_parameter'].sudo().get_param(
            'petshop.max_pets_per_cage', default='10'))
        for pet in self:
            cage = pet.cage_id
            if cage and len(cage.pet_ids) > max_pets:
                raise UserError(_(
                    "Cage '%(cage)s' cannot hold more than %(max)d pets "
                    "(currently %(count)d).",
                    cage=cage.name or cage.code or str(cage.id),
                    max=max_pets,
                    count=len(cage.pet_ids),
                ))

    def action_show_system_params(self):
        """EXERCISE (System Parameters 2): show the web.base.url and
        database.create_date system parameters in a toast.
        The 'display_notification' client action is registered by the web
        module (web/static/src/webclient/actions/client_actions.js) and
        forwards title/message/type/sticky to the notification service."""
        params = self.env['ir.config_parameter'].sudo()
        web_base_url = params.get_param('web.base.url', default='(not set)')
        create_date = params.get_param('database.create_date', default='(not set)')
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Petshop System Parameters'),
                'message': _(
                    "web.base.url: %(url)s | database.create_date: %(date)s",
                    url=web_base_url,
                    date=create_date,
                ),
                'type': 'info',
                'sticky': False,
            },
        }

    # -------------------------------------------------------------
    # | EXERCISE (SQL Optimization)
    # -------------------------------------------------------------
    def get_top_species_sql(self):
        """EXERCISE (SQL 1): return the top 3 species with the most pets,
        raw SQL JOIN + GROUP BY + LIMIT. No parameters needed: the query
        contains no user input.
        Note: s.name is a translated (JSONB) column, so dictfetchall()
        returns the full language dict, e.g. {'en_US': 'Dog'}, matching
        the pet name output in the guide's shell example."""
        query = """
            SELECT s.id, s.name AS species, COUNT(p.id) AS pet_count
            FROM   petshop_species s
            LEFT JOIN petshop_pet p ON p.species_id = s.id
            GROUP  BY s.id, s.name
            ORDER  BY pet_count DESC
            LIMIT  3
        """
        self.env.cr.execute(query)
        return self.env.cr.dictfetchall()

    def get_species_gender_stats_orm(self):
        """EXERCISE (SQL 2): count pets per (species_id, gender) in one
        single formatted_read_group call. Each result row carries the
        grouped values plus '__count'."""
        return self.formatted_read_group(
            domain=[],
            groupby=['species_id', 'gender'],
            aggregates=['__count'],
        )
