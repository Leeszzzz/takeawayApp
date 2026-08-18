<template>
  <div class="background">
    <div class="search">
      <input class="searchInput" v-model="searchContent"/>
      <button class="searchBtn" ref="searchBtn" @click="search">搜索</button>
    </div>
    <div class="classification">
      <div class="classificationContent" v-for="(clsContent,i) in classifications" :key="i">
        <p class="classificationName">{{ clsContent.name }}</p>
      </div>
    </div>
    <div class="dishes">
      <div class="dish" v-for="(dish,i) in dishes" :key="i" @click="toDish(dish)">
        <img class="dishImg" :src="'/images'+dish.image" alt=""/>
        <p class="dishName">{{ dish.name }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import {ref, onMounted} from 'vue';
import axios from 'axios'
import {useRoute, useRouter} from 'vue-router'

const router = useRouter()
const searchContent = ref();
const dishes = ref([]);
const classifications = ref([])

onMounted(() => {
      axios.get("/dish").then((res) => {
        dishes.value = res.data;
      })
      axios.get("/classification/classifications").then((res) => {
        classifications.value = res.data;
      })
    }
)

function search() {
  axios.post("/dish/merchant_code", null, {
    params: {
      merchant_code: searchContent.value,
    }
  }).then(res => {
    const dishes = res.data
    console.log(dishes)
    dishes.forEach(dish => console.log(dish.name))
  })
}

function toDish(dish){
  router.push({
    name:"dishPage",
    query:{dish_id:dish.id}
  })
}
</script>


<style scoped>
.background {
  width: 100vw;
  height: 100%;
  display: flex;
  flex-direction: column;
  background-color: #ffa600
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
  background-color: #ffbb00;
  padding: 0;
  margin: 0;
  border: none;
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
  gap:1%;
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

.dishes {
  display: flex;
  flex-direction: row;
  flex: 6;
  width: 100vw;
  overflow-x: hidden;
  overflow-y: scroll;
  flex-wrap: wrap;
}

.dish {
  display: flex;
  flex-direction: column;
  width: 48%;
  height: auto;
  aspect-ratio: 1 / 1;
  justify-content: center;
  align-items: center;
  border-radius: 10px;
  margin: 1%;
  background-color: #ffbb00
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