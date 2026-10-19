<template>
  <div class="background">
    <div class="search">
      <button class="backBtn" @click="router.push({name:'homePage'})">←</button>
      <input class="searchInput" v-model="searchContent"/>
      <button class="searchBtn" ref="searchBtn" @click="search(searchContent)">搜索</button>
    </div>
    <div class="dishes-scroll">
      <div class="dishes" v-if="dishes.length > 0">
        <div class="dish" v-for="(dish,i) in dishes" :key="i" @click="toMenu(dish)">
          <img class="dishImg" :src="'/images'+dish.image" alt=""/>
          <p class="dishName">{{ dish.name }}</p>
        </div>
      </div>
      <div v-else class="dishes">
        暂无结果
      </div>
    </div>
  </div>
</template>

<script setup>
import {ref, onMounted} from 'vue';
import {dishApi, classificationApi} from "../../api/index.js"
import {useRouter} from 'vue-router'
import {useMerchantStore} from "../../stores/useMerchantStore.js";
import {useClassificationStore} from "../../stores/useClassificationStore.js";

const router = useRouter()
const merchantStore = useMerchantStore()
const classificationStore = useClassificationStore()
const searchContent = ref();
const dishes = ref([]);

onMounted(async () => {
      const res = await dishApi.getDishByClassificationId(classificationStore.classification_id)
      dishes.value = res.data
    }
)

async function search(search_content) {
  if (!search_content || !search_content.trim()) {
    return
  }
  const res = await dishApi.searchDishByName(search_content.trim())
  dishes.value = res.data
}

function toMenu(dish) {
  merchantStore.merchant_id = dish.merchant_id
  router.push({
    name: "menuPage"
  })
}
</script>


<style scoped>
.background {
  width: 100%;
  height: 100vh;
  display: flex;
  flex-direction: column;
  gap: 2px;
  background-color: #ffa600;
}

.search {
  width: 100vw;
  display: flex;
  flex-direction: row;
  flex: 0.5;
  border: #ffbb00 1px solid;
}

.backBtn {
  flex: 1;
  border: none;
  background-color: #ff6a00;
}

.searchInput {
  height: 100%;
  flex: 5;
  background-color: #f1f1f1;
  padding: 0 12px;
  margin: 0;
  border: none;
  outline: none;
  box-sizing: border-box;
  font-size: 25px;
  min-width: 0;
}

.searchBtn {
  height: 100%;
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #ffa600;
  border: none;
}

.dishes-scroll {
  flex: 6;
  width: 100vw;
  overflow-y: auto;
  overflow-x: hidden;
}

.dishes {
  column-count: 2;
  column-gap: 2%;
  width: 100%;
}

.dish {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  break-inside: avoid;
  -webkit-column-break-inside: avoid;
  margin-bottom: 2%;
  border-radius: 10px;
  background-color: #ffbb00;
}

.dishImg {
  flex: 1;
  width: 90%;
  padding: 10px;
  border-radius: 20px;
}

.dishName {
  font-size: 20px;
  font-family: kaiti;
}

</style>