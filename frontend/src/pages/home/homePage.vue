<template>
  <div class="background">
    <div class="search">
      <input class="searchInput" v-model="searchContent"/>
      <button class="searchBtn" ref="searchBtn" @click="search(searchContent)">搜索</button>
    </div>
    <div class="classification">
      <div class="classificationContent" v-for="(classification,i) in classifications" :key="i">
        <p class="classificationName" @click="toFilteredDishPage(classification.id)">{{ classification.name }}</p>
      </div>
    </div>
    <div class="dishes-scroll">
      <div class="dishes" v-if="dishes">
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
const classifications = ref([])

onMounted(() => {
      dishApi.getDishAll().then((res) => {
        dishes.value = res.data;
      })
      classificationApi.getClassifications().then((res) => {
        classifications.value = res.data;
      })
    }
)

async function search(search_content) {
  if(!search_content || !search_content.trim()){return}
  const res = await dishApi.searchDishByName(search_content.trim())
  dishes.value = res.data
}

function toMenu(dish) {
  merchantStore.merchant_id = dish.merchant_id
  router.push({
    name: "menuPage"
  })
}

function toFilteredDishPage(classification_id) {
  classificationStore.classification_id = classification_id
  router.push({
    name: "filteredDishPage"
  })
}
</script>


<style scoped>
.background {
  width: 100vw;
  height: 100%;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.search {
  width: 100vw;
  display: flex;
  flex-direction: row;
  flex: 0.5;
  border: #ffbb00 1px solid;
}

.searchInput {
  height: 100%;
  display: flex;
  flex: 9;
  background-color: #f1f1f1;
  padding: 0 12px;
  margin: 0;
  border: none;
  outline: none;
  box-sizing: border-box;
  font-size: 15px;
}

.searchBtn {
  height: 100%;
  display: flex;
  flex: 1;
  justify-content: center;
  align-items: center;
  background-color: #ffa600;
  padding: 0;
  margin: 0;
  border: none;
}

.classification {
  display: flex;
  flex: 2;
  width: 100vw;
  flex-wrap: wrap;
  border: #ffbb00 1px solid;
  gap: 1%;
  padding: 10px;
}

.classificationContent {
  width: 24.2%;
  height: 48%;
  align-content: center;
  background-color: #ffbb00;
  border-radius: 10px;
}

.classificationName {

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