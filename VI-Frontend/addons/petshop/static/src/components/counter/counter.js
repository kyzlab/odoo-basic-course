/** @odoo-module */
// The /** @odoo-module */ directive is REQUIRED.
// Without it, Odoo will not recognize this file as an ES module
// and you will get "Cannot use import statement outside a module" error.

import { Component, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";

function getTodayAsInteger() {
    const today = new Date();
    const yy    = String(today.getFullYear()).slice(-2);
    const mm    = String(today.getMonth() + 1).padStart(2, '0');
    const dd    = String(today.getDate()).padStart(2, '0');
    return parseInt(`${yy}${mm}${dd}`, 10);  // e.g. 260527 for 2026-05-27
}

export class Counter extends Component {
    static template = "petshop.Counter";   // must match t-name in XML

    // EXERCISE 3: optional min/max props, passed from the view:
    //   <widget name="counter" min="0" max="3000000"/>
    // Note: attributes declared in XML arrive as STRINGS,
    // so the getters below convert them with Number().
    static props = {
        min: { type: String, optional: true },
        max: { type: String, optional: true },
    };

    setup() {
        // useState creates a reactive state proxy.
        // When state.value changes, the component automatically re-renders.
        this.state = useState({
            value: getTodayAsInteger(),
            today: getTodayAsInteger(),  // EXERCISE 1: reference value for colors
            step: 1,                     // EXERCISE 2: increment/decrement step
            history: [],                 // EXERCISE 4: history of changed values
        });
    }

    // EXERCISE 1: used by t-att-class in the template
    get isBelowToday() {
        return this.state.value < this.state.today;
    }

    get isAboveToday() {
        return this.state.value > this.state.today;
    }

    // EXERCISE 3: used by t-att-disabled in the template.
    // Value is at the boundary when min/max is defined and reached.
    get atMin() {
        if (this.props.min === undefined || this.props.min === null) {
            return false;
        }
        const min = Number(this.props.min);
        return !Number.isNaN(min) && this.state.value <= min;
    }

    get atMax() {
        if (this.props.max === undefined || this.props.max === null) {
            return false;
        }
        const max = Number(this.props.max);
        return !Number.isNaN(max) && this.state.value >= max;
    }

    increment() {
        if (this.atMax) return;  // EXERCISE 3: hard stop at max
        this.state.value += this.state.step;
        this.pushHistory(this.state.value);
    }

    decrement() {
        if (this.atMin) return;  // EXERCISE 3: hard stop at min
        this.state.value -= this.state.step;
        this.pushHistory(this.state.value);
    }

    reset() {
        this.state.value = getTodayAsInteger();
        this.pushHistory(this.state.value);
    }

    // EXERCISE 2: t-on-change handler — update step from the <select>
    onStepChange(ev) {
        this.state.step = parseInt(ev.target.value, 10) || 1;
    }

    // EXERCISE 4: keep the history bounded so it never grows forever
    pushHistory(value) {
        this.state.history.push(value);
        if (this.state.history.length > 50) {
            this.state.history.shift();
        }
    }
}

// Register the widget so it can be used in XML views with <widget name="counter"/>
registry.category("view_widgets").add("counter", { component: Counter });
