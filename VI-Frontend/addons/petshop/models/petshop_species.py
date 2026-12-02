# -*- coding: utf-8 -*-
from odoo import api, fields, models

class PetshopSpecies(models.Model):
    _name = "petshop.species"
    _description = "Pet Species"

    name = fields.Char('Species Name', required=True)
    environment = fields.Selection([
        ('water',  'Underwater'),
        ('ground', 'On Land'),
        ('sky',    'In the Sky'),
    ], string='Habitat', default='ground')
    is_rare = fields.Boolean('Rare Species', default=False)
    # One2many — reverse of species_id in petshop.pet
    pet_ids = fields.One2many(
        comodel_name='petshop.pet',
        inverse_name='species_id',
        string='Pets'
    )

    @api.model
    def get_species_dashboard_stats(self):
        """EXERCISE (Dashboard 4): Return statistics for the Species Dashboard
        client action. Called from JavaScript via ORM service.
        Must be public (no underscore prefix) to be callable remotely."""
        Species = self.env['petshop.species']

        habitat_groups = Species.formatted_read_group(
            domain=[('id', '!=', False)],
            fields=['environment'],
            groupby=['environment'],
        )
        env_labels = dict(self._fields['environment'].selection)

        return {
            'species_count': Species.search_count([]),
            'rare_species': Species.search_count([('is_rare', '=', True)]),
            'by_habitat': [
                {
                    'habitat': g.get('environment') or 'unknown',
                    'label': env_labels.get(g.get('environment'), 'Unknown'),
                    'count': g.get('__count', 0),
                }
                for g in habitat_groups
            ],
        }
