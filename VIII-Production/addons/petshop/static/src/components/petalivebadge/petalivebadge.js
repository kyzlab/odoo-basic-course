/** @odoo-module */

import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

// EXERCISE 3: boolean value → badge label and Bootstrap color
const ALIVE_CONFIG = {
    true:  { label: "🟢 Alive",     color: "success" },
    false: { label: "⚫ Deceased",  color: "dark"    },
};

export class PetAliveBadge extends Component {
    static template = "petshop.PetAliveBadge";

    static props = { ...standardFieldProps };

    get badgeConfig() {
        const value = !!this.props.record.data[this.props.name];
        return ALIVE_CONFIG[String(value)];
    }
}

// Register in "fields" registry — usage restricted to Boolean fields.
registry.category("fields").add("pet_alive_badge", {
    component: PetAliveBadge,
    displayName: "Pet Alive Badge",
    supportedTypes: ["boolean"],
});
