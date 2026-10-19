import {defineStore} from "pinia";
import {ref} from "vue";

export const useOrderStore = defineStore('order', () => {
    const order_id = ref(null)

    return {order_id}
})