<template>
  <el-container>
    <el-header>
      <el-button style="margin-top: 2vh" @click="router.back()">返回</el-button>
    </el-header>
    <el-divider style="margin: 0"/>
    <el-main style="display: flex;flex-direction:column;gap: 2vh">
      <el-card v-for="(orderHistory,i) in orderHistories" :key="i">
        <template #header>
          <el-text tag="b" size="large">订单 {{ orderHistory.order.id }}</el-text>
        </template>
        <div style="display: flex;flex-direction: column;">
          <el-text v-for="(item,j) in orderHistory.items" :key="j" style="align-self: flex-start;">
            {{ item.dish_name }} {{ item.dish_price }}￥ × {{ item.number }}
          </el-text>
        </div>
        <template #footer>
          <div style="display: flex;justify-content: space-between">
            <div style="display: flex;flex-direction: row">
              <el-text>总价：</el-text>
              <el-text tag="b" type="danger" size="large">{{ orderHistory.order.price_sum }}￥</el-text>
            </div>
            <div style="display: flex;flex-direction: row">
              <el-text>状态：</el-text>
              <el-text tag="b" size="large">{{ getStatus(orderHistory.order.status) }}</el-text>
            </div>
          </div>
        </template>
      </el-card>
    </el-main>
  </el-container>
</template>

<script setup>
import {useRouter} from "vue-router";
import {onMounted, ref} from "vue";
import {orderApi} from "../../../api/index.js";

const router = useRouter();
const orderHistories = ref()

onMounted(async () => {
  const orderRes = await orderApi.getOrders()
  orderHistories.value = orderRes.data
})

function getStatus(status) {
  switch (status) {
    case 0:
      return "已取消"
    case 1:
      return "未提交"
    case 2:
      return "待骑手取餐"
    case 3:
      return "待骑手送达"
    case 4:
      return "已完成"
    default:
      return "错误状态"
  }
}
</script>

<style scoped>
p {
  padding: 0;
  margin: 0;
}
</style>