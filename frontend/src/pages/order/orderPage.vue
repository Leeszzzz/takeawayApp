<template>
  <div class="background">
    <div class="itemContent" v-if="items">
      <div class="item"
      v-for="(item,i) in items"
      :key="i">
        <img class="dishImg" :src="'/images'+dishes?.find(dish=>dish.id === item.id)?.image" alt="">
        <div class="itemInfo">
          <div class="dishName">{{item.dish_name}}</div>
          <div class="dishPrice">{{item.dish_price}}</div>
          <div class="dishNumber">x{{item.number}}</div>
        </div>
      </div>
    </div>
    <div class="orderBtns">
      <button class="cancel">取消</button>
      <button class="submit">确认订单</button>
    </div>
  </div>
</template>

<script setup>
import {useRoute} from 'vue-router'
import {onMounted, ref} from "vue";
import axios from "axios";

const route = useRoute()
const items = ref([])
const order = ref()
const dishes = ref([])

onMounted(() => {
  axios.get(`/dish/merchant/${route.query.merchant_id}`).then((res) => {
    dishes.value = res.data
    return axios.get(`/order/${route.query.order_id}`)
  }).then((res) => {
    order.value = res.data
    return axios.get(`/order/${route.query.order_id}/item`)
  }).then((res) => {
    items.value = res.data
  })
})

function submit(){

}
</script>

<style scoped>
.dishImg {
  width: 100px;
  height: 100px;
  padding: 10px;
  border-radius: 20px;
}
</style>