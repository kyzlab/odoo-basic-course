/** @odoo-module */

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

// EXERCISE 3: view widget that calls the server to get the pet's name
// and displays it inside a Bootstrap badge.
export class PetBadge extends Component {
    static template = "petshop.PetBadge";

    setup() {
        this.orm = useService("orm");   // ORM service: call Python methods from JS
        this.state = useState({ name: "" });

        onWillStart(async () => {
            // New records have no resId yet — nothing to fetch from the server.
            const resId = this.props.record && this.props.record.resId;
            if (!resId) return;
            try {
                this.state.name = await this.orm.call(
                    "petshop.pet",   // model name
                    "get_pet_name",  // Python method (must be public)
                    [resId],         // positional args: record id
                );
            } catch (err) {
                console.warn("PetBadge: server call failed", err);
            }
        });
    }
}

// Register the widget so it can be used in XML views with <widget name="petbadge"/>
registry.category("view_widgets").add("petbadge", { component: PetBadge });
