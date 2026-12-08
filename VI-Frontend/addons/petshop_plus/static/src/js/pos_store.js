/** @odoo-module */

import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

// Remember the last word that triggered a notification.
// getProductsBySearchWord() is called from a getter, so it runs on every re-render.
// Without this guard the notification would be shown repeatedly.
let lastNotifiedWord = "";

patch(PosStore.prototype, {
    getProductsBySearchWord(searchWord, products) {
        // 1. Pre-processing: runs BEFORE the original logic
        console.log("[petshop_plus] Going to search ...", searchWord);

        /*
        * Exercise 3: block short search keywords.
        * If the search word is shorter than 2 characters, return an empty array
        * instead of calling the original method.
        */
        // Keyword too short: skip the original method and return no results
        if (searchWord.length < 2) {
            return [];
        }

        // 2. Call the original method; ...arguments forwards all parameters unchanged
        const result = super.getProductsBySearchWord(...arguments);

        // 3. Post-processing: runs AFTER the original logic
        if (searchWord !== lastNotifiedWord) {
            lastNotifiedWord = searchWord;
            // this.notification is the notification service injected into PosStore
            this.notification.add(
                `Found ${result.length} product(s) for "${searchWord}"`,
                { type: "info" }
            );
        }

        // 4. Return the original result because we do not want to change it
        return result;
    },
});
