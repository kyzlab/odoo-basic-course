/** @odoo-module */

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

// EXERCISE 4: second client action — statistics for petshop.species:
// number of species, rare species, and species grouped by habitat.
export class PetshopSpeciesDashboard extends Component {
    static template = "petshop.SpeciesDashboard";

    setup() {
        this.orm = useService("orm");

        this.state = useState({
            loading: true,
            speciesCount: 0,
            rareSpecies: 0,
            byHabitat: [],
        });

        onWillStart(() => this._loadStats());
    }

    async _loadStats() {
        const stats = await this.orm.call(
            'petshop.species',               // model
            'get_species_dashboard_stats',   // Python method
            [],                              // positional args
        );
        Object.assign(this.state, {
            speciesCount: stats.species_count,
            rareSpecies: stats.rare_species,
            byHabitat: stats.by_habitat,
            loading: false,
        });
    }

    async onRefreshClick() {
        this.state.loading = true;
        try {
            await this._loadStats();
        } finally {
            this.state.loading = false;
        }
    }
}

// Register with tag "petshop.species_dashboard" — must match ir.actions.client tag in XML.
registry.category("actions").add("petshop.species_dashboard", PetshopSpeciesDashboard);
