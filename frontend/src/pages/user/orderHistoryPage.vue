<template>
  <div class="background">
    <div class="header">
      <button style="flex:1;max-width: 20vw;border: none;font-size: 20px" @click="router.back()">返回</button>
    </div>
    <div class="body">
      <div v-for="(orderHistory,i) in orderHistories" :key="i">
        <div v-for="(item,j) in orderHistory.items" :key="j">
          {{ item.dish_name }} {{ item.dish_price }}￥ x {{ item.number }}
        </div>
        <div>总价</div>
        <div>{{ orderHistory.order.price_sum }}￥</div>
        <div>状态</div>
        <div>{{ getStatus(orderHistory.order.status) }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import {useRouter} from "vue-router";
import {onMounted, ref} from "vue";
import {orderApi} from "../../api/index.js";

const router = useRouter();
const orderHistories = ref()

onMounted(async () => {
  const orderRes = await orderApi.getOrders()
  // orders.value = orderRes.data
  // for (const order of orders.value) {
  //   const itemRes = await orderApi.getItemsByOrderId(order.id)
  //   items.value.push(...itemRes.data)
  // }
  orderHistories.value = orderRes.data
})

function getItems(items, orderId) {
  return items.filter(item => item.order_id === orderId && item.number !== 0)
}

function getStatus(status) {
  switch (status) {
    case 1:
      return "未提交"
    case 2:
      return "待取餐"
    case 3:
      return "待送达"
    case 4:
      return "已完成"
    default:
      return "错误状态"
  }
}
</script>

<style scoped>
.background {
  display: flex;
  flex-direction: column;
  height: 100%;
  width: 100%;
}

.header {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.body {
  flex: 16;
  display: flex;
  flex-direction: column;
  padding: 10px;
  font-size: 18px;
  gap: 5vh;
}
</style>