import {defineStore} from "pinia";
import {computed, ref} from "vue";

export const useUserStore = defineStore('user', () => {
    const token = ref(localStorage.getItem("token") || null)
    const user = ref(JSON.parse(localStorage.getItem("user")) || null)

    const isLoggedIn = computed(() => !!token.value)
    const user_id = computed(() => user.value?.id ?? null)

    function setAuth(newToken, newUser) {
        token.value = newToken;
        user.value = newUser;
        localStorage.setItem("token", token.value);
        localStorage.setItem("user", JSON.stringify(newUser));
    }

    function logout() {
        token.value = null;
        user.value = null;
        localStorage.removeItem("token");
        localStorage.removeItem("user");
    }

    return {token, user, isLoggedIn, user_id, setAuth, logout};
})