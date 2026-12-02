/** @odoo-module */

import { Component, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

// Map each state value → Bootstrap badge color and display label.
// Add or remove entries to match your petshop.pet state selection values.
const STATE_CONFIG = {
    available:  { label: "Available",  color: "success" },
    reserved:   { label: "Reserved",   color: "warning" },
    vaccinated: { label: "Vaccinated", color: "primary" },
    sick:       { label: "Sick",       color: "danger"  },
    quarantine: { label: "Quarantine", color: "warning" },
    sold:       { label: "Sold",       color: "info"    },
    removed:    { label: "Removed",    color: "secondary" },
};

export class PetStateBadge extends Component {
    static template = "petshop.PetStateBadge";

    // Spread standardFieldProps into static props so OWL validates
    // incoming props correctly (record, name, readonly, required, etc.).
    static props = { ...standardFieldProps };

    setup() {
        // EXERCISE 2: when "editing" is true, render a <select> instead of the badge
        this.state = useState({ editing: false });
    }

    /**
     * Compute badge config from the current field value.
     * props.name  — the technical field name (e.g., "state")
     * props.record.data — plain object with all field values of the open record
     */
    get badgeConfig() {
        const value = this.props.record.data[this.props.name];
        return STATE_CONFIG[value] || { label: value || "—", color: "secondary" };
    }

    // EXERCISE 2: current raw value, used to pre-select the right <option>
    get currentValue() {
        return this.props.record.data[this.props.name];
    }

    // EXERCISE 2: dropdown options derived from STATE_CONFIG
    get stateOptions() {
        return Object.entries(STATE_CONFIG).map(([value, cfg]) => ({
            value,
            label: cfg.label,
        }));
    }

    // EXERCISE 2: only editable when the widget is NOT readonly
    startEditing() {
        if (!this.props.readonly) {
            this.state.editing = true;
        }
    }

    stopEditing() {
        this.state.editing = false;
    }

    // EXERCISE 2: write the selected value back into the record
    onSelectChange(ev) {
        const newValue = ev.target.value;
        if (newValue) {
            this.props.record.update({ [this.props.name]: newValue });
        }
        this.stopEditing();
    }
}

// Register in "fields" registry.
// supportedTypes: restrict usage to Selection fields only.
// Odoo warns in the browser console if this widget is applied to a wrong type.
registry.category("fields").add("pet_state_badge", {
    component: PetStateBadge,
    displayName: "Pet State Badge",
    supportedTypes: ["selection"],
});
