<template>
  <el-container style="height: 100vh; overflow: hidden;">
    <el-header style="display: flex;flex-direction: row;gap: 5vw;">
      <div>
        <el-button style="margin-top: 2vh" @click="backBtn">返回</el-button>
      </div>
      <div style="margin-top: 1vh" v-if="merchantInfo">
        <el-text tag="p" style="font-weight: bolder;font-size:large;color:black">{{ merchantInfo.name }}</el-text>
        <el-text tag="p" size="small">{{ merchantInfo.address }}</el-text>
      </div>
    </el-header>
    <el-divider style="margin: 0"/>
    <el-container v-if="dishes" style="min-height: 0;">
      <el-aside style="width: auto; min-height: 0; overflow: hidden;">
        <div style="height: 100%;width:100%;overflow-y: auto;scrollbar-width: none;">
          <ul style="margin: 0;padding: 0;font-size: large;font-family: fangsong;font-weight: bolder">
            <li class="typeContent"
                :class="{active:currentType === null}"
                @click="changeType(null)">全部
            </li>
            <li class="typeContent"
                :class="{active:currentType === dish.type}"
                v-for="(dish,i) in dishes"
                :key="i"
                @click="changeType(dish.type)">{{ dish.type }}
            </li>
          </ul>
        </div>
      </el-aside>
      <el-divider style="margin: 0;height: 100%" direction="vertical"/>
      <el-container>
        <el-main style="flex: 1; min-height: 0; overflow: hidden;padding-bottom: 0">
          <el-scrollbar>
            <div style="display: flex;flex-direction: column;gap: 2vw;">
              <div style="display: flex;flex-direction: row;"
                   v-if="insightDishes"
                   v-for="(dish,i) in insightDishes"
                   :key="i">
                <el-image style="width: 30vw;height: 20vw;"
                          fit="cover"
                          :src="dish.image"
                          alt=""
                          @click="toDish(dish.id)"/>
                <div
                    style="padding:2vw;display: flex;flex-direction: column;text-align:left;flex:1;justify-content: space-between;align-items: center;">
                  <el-text style="width: 100%;font-size: larger;color: black;font-weight: bolder;font-family:fangsong"
                           @click="toDish(dish.id)">{{ dish.name }}
                  </el-text>
                  <el-text style="width: 100%;font-size: large;color: red;font-family: fangsong;font-weight: bolder"
                           @click="toDish(dish.id)">{{ dish.price }}￥
                  </el-text>
                  <div
                      style="width: 50%;display: flex;flex-direction: row;justify-content: space-between;align-items: center;">
                    <el-button size="small" circle @click="countSub(dish.id)">-</el-button>
                    <el-text>
                      {{ items?.find(item => item.dish_id === dish.id)?.number || 0 }}
                    </el-text>
                    <el-button size="small" circle @click="countAdd(dish.id)">+</el-button>
                  </div>
                </div>
              </div>
            </div>
          </el-scrollbar>
        </el-main>
        <el-divider style="margin: 0"/>
        <el-footer
            style="height:10vh;display: flex;flex-direction: row;justify-content: space-between;align-items: center;gap: 10vw;">
          <el-button circle style="width:15vw;height: 15vw;" @click="showItems">
            <el-icon :size="'7vw'">
              <ShoppingCart />
            </el-icon>
          </el-button>
          <div style="height:10vh;display: flex;flex-direction: row;justify-content: center;align-items: center;gap: 10vw;">
            <el-text style="font-size: large;color: red;font-family: fangsong;font-weight: bolder">
              {{ sumPrice(items) || 0 }}￥
            </el-text>
            <el-button @click="submit">去结算</el-button>
          </div>
        </el-footer>
      </el-container>
    </el-container>
  </el-container>
  <el-drawer v-model="showItemsDraw" direction="btt" size="80%" title="购物车" style="padding-top: 2vh">
    <div style="min-height: 0;flex:1;display: flex;flex-direction: column;gap: 2vh;">
      <el-card style="flex-shrink: 0;"
               v-for="(item,i) in items"
               :key="i"
               v-if="items">
        <div style="display: flex;flex-direction: row;">
          <el-image style="height: 20vw;width: 30vw" :src="dishes?.find(dish=>dish.id === item.dish_id)?.image" alt=""/>
          <div style="display: flex;flex-direction: column;padding: 2vw;flex:1;font-family: fangsong;gap: 1vw">
            <el-text style="width: 100%;font-size: larger;font-weight: bolder;color: black">
              {{ item.dish_name }}
            </el-text>
            <el-text style="width: 100%;font-size: larger;font-weight: bolder;color: red">
              {{ item.dish_price }}￥
            </el-text>
            <el-text style="width: 100%;font-size: medium;color: black">×{{ item.number }}份</el-text>
          </div>
        </div>
      </el-card>
    </div>
  </el-drawer>
</template>

<script setup>
import {onMounted, ref} from 'vue'
import {useRoute, useRouter} from 'vue-router'
import {dishApi, merchantApi, orderApi} from "../../../api/index.js";
import {useMerchantStore} from "../../../stores/useMerchantStore.js";
import {useDishStore} from "../../../stores/useDishStore.js";
import {useOrderStore} from "../../../stores/useOrderStore.js";
import {useUserStore} from "../../../stores/useUserStore.js";
import {ElMessage} from "element-plus";

const router = useRouter();
const userStore = useUserStore();
const merchantStore = useMerchantStore();
const dishStore = useDishStore();
const orderStore = useOrderStore();
const dishes = ref()
const insightDishes = ref()
const merchantInfo = ref()
const order = ref()
const items = ref([])
const showItemsDraw = ref(false)
const currentType = ref(null)

onMounted(async () => {
  const dishRes = await dishApi.getDishByMerchantId(merchantStore.merchant_id)
  dishes.value = dishRes.data
  insightDishes.value = dishRes.data

  const merchantRes = await merchantApi.getMerchantById(merchantStore.merchant_id)
  merchantInfo.value = merchantRes.data

  const orderRes = await orderApi.getOrderByUserAndMerchant(merchantInfo.value.id)
  order.value = orderRes.data

  if (order.value) {
    const itemRes = await orderApi.getItemsByOrderId(order.value.id)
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
  // 改样式
  currentType.value = dishType
  // 改内容
  if (!dishType) {
    insightDishes.value = dishes.value
  } else {
    insightDishes.value = dishes.value.filter(dish => {
      return dish.type === dishType
    })
  }
}


function countAdd(dish_id) {
  orderApi.addOrderItem(merchantInfo.value.id, dish_id).then(res => {
    items.value = res.data
    console.log(res.data)
  })
}

function countSub(dish_id) {
  orderApi.subOrderItem(merchantInfo.value.id, dish_id).then(res => {
    items.value = res.data
  })
}

function showItems() {
  showItemsDraw.value = true
}

function submit() {
  if (!items.value)
    return
  let empty = true
  items.value.forEach(item => {
    if (item.number > 0)
      empty = false
  })
  if (!empty) {
    orderStore.order_id = items.value[0].order_id
    merchantStore.merchant_id = merchantInfo.value.id
    router.push({
      name: "userOrderPage"
    })
  } else {
    ElMessage.error("订单为空")
  }
}

function toDish(dish_id) {
  dishStore.dish_id = dish_id
  merchantStore.merchant_id = merchantInfo.value.id
  router.push({
    name: "userDishPage"
  })
}

function backBtn() {
  router.push({
    name: "userHomePage"
  })
}
</script>

<style scoped>
.typeContent {
  padding: 0 10vw;
  display: flex;
  align-items: center;
  justify-content: center;
  height: 7vh;
  text-align: center;
}

.typeContent.active {
  background-color: #409EFF;
  transform: scale(0.98);
}

</style>