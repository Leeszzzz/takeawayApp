<template>
  <div class="background">
    <div class="top-bar">
      <div class="top-bar-left">
        <button class="backBtn" @click="cancel()">返回</button>
      </div>
      <div class="top-bar-right">
        <div class="top-bar-title">我的订单</div>
        <div class="top-bar-userInfo">
          <div class="top-bar-phone">电话：{{ userStore.user.phone }}</div>
          <div class="top-bar-address">地址：{{ userStore.user.address }}</div>
        </div>
      </div>
    </div>
    <div class="orderContent">
      <div class="itemContent"
           v-for="(item,i) in items"
           :key="i"
           v-if="items">
        <div class="item" v-if="item.number">
          <img class="dishImg" :src="'/images'+dishes?.find(dish=>dish.id === item.dish_id)?.image" alt="">
          <div class="itemInfo">
            <div class="dishName">{{ item.dish_name }}</div>
            <div class="dishPrice">{{ item.dish_price }}￥</div>
            <div class="dishNumber">x{{ item.number }} 份</div>
          </div>
        </div>
      </div>
    </div>
    <div class="orderBtns">
      <button class="cancel">取消</button>
      <button class="submit" @click="submit()">确认订单</button>
    </div>
  </div>
</template>

<script setup>
import {useRouter} from 'vue-router'
import {onMounted, ref} from "vue";
import {dishApi, orderApi} from "../../api/index.js";
import {useOrderStore} from "../../stores/useOrderStore.js";
import {useMerchantStore} from "../../stores/useMerchantStore.js";
import {useUserStore} from "../../stores/useUserStore.js";

const router = useRouter()
const orderStore = useOrderStore()
const merchantStore = useMerchantStore()
const userStore = useUserStore()
const items = ref([])
const order = ref()
const dishes = ref([])

onMounted(() => {
  dishApi.getDishByMerchantId(merchantStore.merchant_id).then((res) => {
    dishes.value = res.data
    return orderApi.getOrderById(orderStore.order_id)
  }).then((res) => {
    order.value = res.data
    return orderApi.getItemsByOrderId(orderStore.order_id)
  }).then((res) => {
    items.value = res.data
  })
})

function cancel() {
  router.back()
}

function submit() {
  orderApi.submitOrder(orderStore.order_id).then((res) => {
    router.push({
      name: 'menuPage'
    })
  })
}
</script>

<style scoped>
.background {
  width: 100vw;
  height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  gap: 2px;
}

.top-bar {
  width: 100%;
  background-color: #ff9100;
  display: flex;
  flex-direction: row;
  flex: 1
}

.top-bar-left {
  display: flex;
  flex: 1;
  justify-content: center;
  align-items: center;
}

.top-bar-right {
  display: flex;
  flex-direction: row;
  gap: 20px;
  flex: 3;
  align-items: center;
}

.top-bar-userInfo {
  display: flex;
  flex-direction: column;
}

.backBtn {
  width: 70%;
  height: 70%;
  border-radius: 100px;
  border: rgb(255 255 255 / 0.4) 2px solid;
  background-color: rgb(255 255 255 / 0.4);
  font-size: 20px;
}

.top-bar-title {
  font-size: 30px;
  font-weight: bold;
}

.orderContent {
  background-color: #ffb600;
  width: 100%;
  height: 80%;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}

.itemContent {
}

.item {
  display: flex;
  flex-direction: row;
}

.dishImg {
  width: 100px;
  height: 100px;
  padding: 10px;
  border-radius: 20px;
}

.itemInfo {
  display: flex;
  flex-direction: column;
  margin: 10px;
  gap: 5px;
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

.dishNumber {

}

.orderBtns {
  background-color: #ff9100;
  width: 100%;
  display: flex;
  flex: 1
}

.cancel {
  flex: 1;
  border: rgb(255 255 255 / 0.4) 2px solid;
  margin: 10px;
  background-color: #ff6a00;
  border-radius: 100px;
}

.submit {
  flex: 3;
  border: rgb(255 255 255 / 0.4) 2px solid;
  margin: 10px;
  background-color: #ffb600;
  border-radius: 100px;
}
</style>