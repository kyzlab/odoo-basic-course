/** @odoo-module */

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class PetshopDashboard extends Component {
    static template = "petshop.Dashboard";

    setup() {
        this.orm = useService("orm");
        // EXERCISE 3: action service to navigate to a filtered list view
        this.actionService = useService("action");

        // Initialize state with loading flag and empty stats
        this.state = useState({
            loading: true,
            totalPets: 0,
            alivePets: 0,
            sickPets: 0,
            vaccinatedPets: 0,   // EXERCISE 1
            speciesCount: 0,
            byGender: [],
        });

        // onWillStart: async, runs BEFORE first render.
        // Odoo waits for the Promise to resolve, so stats appear on first paint.
        onWillStart(() => this._loadStats());
    }

    // EXERCISE 2: loading logic extracted into a method so the
    // Refresh button can call it again.
    async _loadStats() {
        const stats = await this.orm.call(
            'petshop.pet',          // model
            'get_dashboard_stats',  // Python method
            [],                     // positional args
        );
        Object.assign(this.state, {
            totalPets: stats.total_pets,
            alivePets: stats.alive_pets,
            sickPets: stats.sick_pets,
            vaccinatedPets: stats.vaccinated_pets,
            speciesCount: stats.species_count,
            byGender: stats.by_gender,
            loading: false,
        });
    }

    // EXERCISE 2: re-fetch the stats from the server
    async onRefreshClick() {
        this.state.loading = true;
        try {
            await this._loadStats();
        } finally {
            this.state.loading = false;
        }
    }

    // EXERCISE 3: open the petshop.pet list view pre-filtered on sick pets
    onSickCardClick() {
        this.actionService.doAction({
            type: "ir.actions.act_window",
            name: "Sick Pets",
            res_model: "petshop.pet",
            views: [[false, "list"], [false, "form"]],
            domain: [["state", "=", "sick"]],
            target: "current",
        });
    }
}

// Register with tag "petshop.dashboard" — must match ir.actions.client tag in XML.
registry.category("actions").add("petshop.dashboard", PetshopDashboard);
