import {defineStore} from "pinia";
import {ref} from "vue";

export const useDishStore = defineStore('dish', () => {
    const dish_id = ref(null)

    return {dish_id}
})