import {defineStore} from "pinia";
import {ref} from "vue";

export const useMerchantStore = defineStore("merchant", () => {
    const merchant_id = ref(null)

    return {merchant_id}
})