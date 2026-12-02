/** @odoo-module */

import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

// EXERCISE 1: gender value → badge label and Bootstrap color
const GENDER_CONFIG = {
    male:   { label: "♂ Male",   color: "primary" },
    female: { label: "♀ Female", color: "danger"  },
};

export class PetGenderBadge extends Component {
    static template = "petshop.PetGenderBadge";

    static props = { ...standardFieldProps };

    get badgeConfig() {
        const value = this.props.record.data[this.props.name];
        return GENDER_CONFIG[value] || { label: value || "—", color: "secondary" };
    }
}

// Register in "fields" registry — usage restricted to Selection fields.
registry.category("fields").add("pet_gender_badge", {
    component: PetGenderBadge,
    displayName: "Pet Gender Badge",
    supportedTypes: ["selection"],
});
