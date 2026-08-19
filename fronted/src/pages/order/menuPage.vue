<template>
  <div class="background">
    <div class="top-bar">
      <div class="top-bar-right" v-if="merchantInfo">
        <div class="merchantName">{{ merchantInfo.name}}</div>
        <div class="merchantAddress">{{ merchantInfo.address }}</div>
      </div>
    </div>
    <div class="menu" v-if="dishes">
      <div class="type">
        <div class="typeContent" @click="changeType(null)">全部</div>
        <div class="typeContent"
             v-for="(dish,i) in dishes"
             :key="i"
             @click="changeType(dish.type)">{{ dish.type }}
        </div>
      </div>
      <div class="dish">
        <div class="dishContent"
             v-if="insightDishes"
             v-for="(dish,i) in insightDishes"
             :key="i">
          <img class="dishImage"
               :src="'/images'+dish.image"
               alt="">
          <div class="dishInfo">
            <div class="dishName">{{ dish.name }}</div>
            <div class="dishPrice">{{ dish.price }}￥</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import {onMounted, ref} from 'vue'
import {useRoute} from 'vue-router'
import axios from "axios";

const route = useRoute();
const dishes = ref()
const insightDishes = ref()
const merchantInfo = ref()

onMounted(() => {
  axios.get(`/dish/merchant/${route.query.merchant_id}`).then(res => {
    if (res.data.length > 0) {
      dishes.value = res.data
      insightDishes.value = res.data
    }
  })
  axios.get(`/merchant/${route.query.merchant_id}`).then(res => {
      merchantInfo.value = res.data
  })
})

function changeType(dishType) {
  if (!dishType) {
    insightDishes.value = dishes.value
  } else {
    insightDishes.value = dishes.value.filter(dish => {
      return dish.type === dishType
    })
  }
}
</script>

<style scoped>
.background {
  width: 100vw;
  height: 100vh;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.top-bar {
  height: 80px;
  background-color: #ff9100;
}

.menu {
  display: flex;
  flex-direction: row;
  background-color: #ffbb00;
  flex: 1;
  overflow: hidden;
}

.type {
  overflow-y: auto;
  background-color: #ffa600;
  flex: 1;
  display: flex;
  flex-direction: column;
}

.typeContent {
  margin: 10px;
  line-height: 50px;
  font-size: 25px;
  font-weight: bold;
  align-content: center;
  text-align: center;
  font-family: kaiti;
}

.dish {
  overflow-y: auto;
  flex: 2;
  display: flex;
  flex-direction: column;
}

.dishContent {
  display: flex;
  flex-direction: row;
}

.dishImage {
  width: 100px;
  height: 100px;
  padding: 10px;
  border-radius: 20px;
}

.dishInfo {
  margin: 20px
}

.dishName {
  font-size: 20px;
  font-weight: bold;
}

.dishPrice {
  font-size: 20px;
  font-weight: bold;
  color: red;
}

.merchantName {
  font-size: 30px;
  font-weight: bold;
  margin: 5px;
}

.merchantAddress {
  font-size: 15px;
  margin: 5px;
}
</style>