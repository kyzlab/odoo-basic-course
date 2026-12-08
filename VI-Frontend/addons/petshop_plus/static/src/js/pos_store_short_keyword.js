/** @odoo-module */

/*
 * Exercise 3: block short search keywords.
 * If the search word is shorter than 2 characters, return an empty array
 * instead of calling the original method.
 */

import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

patch(PosStore.prototype, {
    getProductsBySearchWord(searchWord, products) {
        // Keyword too short: skip the original method and return no results
        if (searchWord.length < 2) {
            return [];
        }
        return super.getProductsBySearchWord(...arguments);
    },
});
