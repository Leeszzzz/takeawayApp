<template>
  <el-container style="display: flex;height: 100%">
    <el-header style="height:10vh;display: flex;flex-direction: row;gap: 5vw">
      <el-button style="margin-top: 2vh" @click="cancel()">返回</el-button>
      <div style="display: flex;flex-direction: column;flex:1;justify-content: center;align-items: center;">
        <el-text style="width: 100%;font-weight: bolder;font-size: larger;color: black">我的订单</el-text>
        <el-text style="width: 100%">电话：{{ userStore.user.phone }}</el-text>
        <el-text style="width: 100%">地址：{{ userStore.user.address }}</el-text>
      </div>
    </el-header>
    <el-divider style="margin: 0"/>
    <el-main style="min-height: 0;flex:1;display: flex;flex-direction: column;gap: 2vh">
      <el-card style="flex-shrink: 0;"
               v-for="(item,i) in items"
               :key="i"
               v-if="items">
        <div style="display: flex;flex-direction: row;">
          <el-image style="height: 20vw;width: 30vw" :src="dishes?.find(dish=>dish.id === item.dish_id)?.image" alt=""/>
          <div style="display: flex;flex-direction: column;padding: 2vw;flex:1;font-family: fangsong;gap: 1vw">
            <el-text style="width: 100%;font-size: larger;font-weight: bolder;color: black">{{
                item.dish_name
              }}
            </el-text>
            <el-text style="width: 100%;font-size: larger;font-weight: bolder;color: red">{{
                item.dish_price
              }}￥
            </el-text>
            <el-text style="width: 100%;font-size: medium;color: black">×{{ item.number }}份</el-text>
          </div>
        </div>
      </el-card>
    </el-main>
    <el-footer style="height: 10vh;display: flex;flex-direction: row;justify-content: right; align-items: center;">
      <el-popconfirm
          confirm-button-text="确定"
          cancel-button-text="取消"
          title="确定取消订单？"
          @confirm="cancelOrder()">
        <template #reference>
        <el-button>取消</el-button>
        </template>
      </el-popconfirm>
      <el-button @click="submitOrder()">确认订单</el-button>
    </el-footer>
  </el-container>
</template>

<script setup>
import {useRouter} from 'vue-router'
import {onMounted, ref} from "vue";
import {dishApi, orderApi} from "../../../api/index.js";
import {useOrderStore} from "../../../stores/useOrderStore.js";
import {useMerchantStore} from "../../../stores/useMerchantStore.js";
import {useUserStore} from "../../../stores/useUserStore.js";
import {ElMessage} from "element-plus";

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
    console.log(res.data)
  })
})

function cancel() {
  router.back()
}

function submitOrder() {
  orderApi.submitOrder(orderStore.order_id).then((res) => {
    router.push({
      name: 'userMenuPage'
    })
  })
}

function cancelOrder() {
  orderApi.cancelOrder(orderStore.order_id).then((res) => {
    if (res.data.status === 0) {
      ElMessage.success("订单已取消")
      router.push({
        name: 'userMenuPage'
      })
    }
  })
}
</script>

<style scoped>
</style>