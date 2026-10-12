import {defineStore} from "pinia";
import {ref} from "vue";

export const useUserStore = defineStore('user', () => {
    const user_id = ref(null)
    const name = ref(null)
    const phone = ref(null)
    const address = ref(null)

    return {user_id, name, phone, address}
})