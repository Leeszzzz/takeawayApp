import {defineStore} from "pinia";
import {ref} from "vue";

export const useClassificationStore = defineStore("classification", () => {
    const classification_id = ref(null)

    return {classification_id}
})