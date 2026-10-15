import {defineStore} from "pinia";
import {ref} from "vue";

export const useUserStore = defineStore('user', () => {
    const user_id = ref(null)
    const name = ref(null)
    const phone = ref(null)
    const address = ref(null)

    function setUser(user) {
        user_id.value = user.user_id
        name.value = user.name
        phone.value = user.phone
        address.value = user.address
    }

    return {user_id, name, phone, address, setUser}
})