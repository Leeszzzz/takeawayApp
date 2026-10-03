<template>
  <div class="background">
    <div class="top-bar">
      <div class="top-bar-left">
        <button class="backBtn" @click="backBtn">←</button>
      </div>
      <div class="top-bar-right" v-if="merchantInfo">
        <div class="merchantName">{{ merchantInfo.name }}</div>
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
               alt=""
               @click="toDish(dish.id)">
          <div class="dishInfo">
            <div class="dishName" @click="toDish(dish.id)">{{ dish.name }}</div>
            <div class="dishPrice" @click="toDish(dish.id)">{{ dish.price }}￥</div>
            <div class="count">
              <button class="countBtn" @click="countSub(dish.id)">-</button>
              <p class="countNumber">{{ items?.find(item => item.dish_id === dish.id)?.number || 0 }}</p>
              <button class="countBtn" @click="countAdd(dish.id)">+</button>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="bottom-bar">
      <div class="total-price">{{ sumPrice(items) || 0 }}￥</div>
      <button class="submitBtn" @click="submit">去结算</button>
    </div>
  </div>
</template>

<script setup>
import {onMounted, ref} from 'vue'
import {useRoute, useRouter} from 'vue-router'
import axios from "axios";
import {useMerchantStore} from "../../stores/useMerchantStore.js";
import {useDishStore} from "../../stores/useDishStore.js";
import {useOrderStore} from "../../stores/useOrderStore.js";

const router = useRouter();
const merchantStore = useMerchantStore();
const dishStore = useDishStore();
const orderStore = useOrderStore();
const dishes = ref()
const insightDishes = ref()
const merchantInfo = ref()
const order = ref()
const items = ref([])

//硬编码测试
const user_id = 2

onMounted(async() => {
  const dishRes = await axios.get(`/dish/merchant/${merchantStore.merchant_id}`)
  dishes.value = dishRes.data
  insightDishes.value = dishRes.data

  const merchantRes = await axios.get(`/merchant/${merchantStore.merchant_id}`)
  merchantInfo.value = merchantRes.data

  const orderRes = await axios.post(`/order/order-by-user-merchant`, {
    user_id: user_id,
    merchant_id: merchantInfo.value.id
  })
  order.value = orderRes.data

  if(order.value) {
    const itemRes = await axios.get(`/order/${order.value.id}/item`)
    items.value = itemRes.data
  }

})

function sumPrice(items) {
  let sum = 0.00
  items.forEach(item => {
    sum = sum + dishes.value.find(dish => dish.id === item.dish_id).price * item.number
  })
  return sum
}

function changeType(dishType) {
  if (!dishType) {
    insightDishes.value = dishes.value
  } else {
    insightDishes.value = dishes.value.filter(dish => {
      return dish.type === dishType
    })
  }
}


function countAdd(dish_id) {
  axios.post(`/order/item/add`, {
    user_id: user_id,
    merchant_id: merchantInfo.value.id,
    dish_id: dish_id
  }).then(res => {
    items.value = res.data
    console.log(res.data)
  })
}

function countSub(dish_id) {
  axios.post(`/order/item/sub`, {
    user_id: user_id,
    merchant_id: merchantInfo.value.id,
    dish_id: dish_id
  }).then(res => {
    items.value = res.data
  })
}

function submit() {
  if(!items.value)
    return
  let empty = true
  items.value.forEach(item => {
    if(item.number>0)
      empty = false
  })
  if(!empty) {
    orderStore.order_id = items.value[0].order_id
    merchantStore.merchant_id = merchantInfo.value.id
    router.push({
      name: "orderPage"
    })
  }else{
    alert("订单为空")
  }
}

function toDish(dish_id) {
  dishStore.dish_id = dish_id
  merchantStore.merchant_id = merchantInfo.value.id
  router.push({
    name: "dishPage"
  })
}

function backBtn() {
  router.push({
    name: "homePage"
  })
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
  display: flex;
  flex-direction: row;
  align-items: center;
}

.top-bar-left {
  display: flex;
  flex: 1;
  justify-content: center;
  align-items: center;
  height: 100%;
  width: 100%;
}

.top-bar-right {
  display: flex;
  flex-direction: column;
  flex: 5;
}

.backBtn {
  background-color: #ff4d00;
  height: 80%;
  aspect-ratio: 1 / 1;
  border: none;
  border-radius: 100px;
  margin: 10px;
  font-size: 30px;
  color: #fff;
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

.count {
  display: flex;
  flex-direction: row;
  height: 20px;
  gap: 10px;
  align-items: center;
}

.countBtn {
  height: 20px;
  aspect-ratio: 1 / 1;
  border-radius: 20px;
  border: none;
}

.countNumber {
  height: 20px;
  text-align: center;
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

.bottom-bar {
  height: 10vh;
  display: flex;
  flex-direction: row;
  align-items: center;
  background-color: #ffa600;
}

.total-price {
  flex: 1;
  height: 100%;
  font-size: 40px;
  font-weight: bold;
  text-align: center;
  align-content: center;
  color: red;
}

.submitBtn {
  height: 70%;
  width: 100px;
  margin-right: 20px;
  background-color: #ff6a00;
  border-radius: 20px;
  border: none;
  font-size: 20px;
  font-weight: bold;
  color: white;
}
</style>