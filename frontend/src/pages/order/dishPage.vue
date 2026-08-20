<template>
  <div v-if="dish" class="background">
    <div class="backContent">
      <button class="backBtn" @click="backBtn">⬅</button>
    </div>
    <img class="dishImg" :src="'/images'+dish.image" alt=""/>
    <div class="dishName">{{dish.name}}</div>
    <div class="dishPrice">{{dish.price+"￥"}}</div>
    <div class="dishInfo">{{dish.info}}</div>
    <div class="btnContainer">
      <button class="orderBtn" @click="orderBtn(dish)">订单</button>
      <button class="addBtn" @click="addBtn(dish)">加入购物车</button>
    </div>
  </div>
</template>

<script setup>
import {useRoute,useRouter} from "vue-router";
import {onMounted, ref} from "vue";
import axios from "axios";

const route = useRoute();
const router = useRouter();
const dish = ref()

onMounted(() => {
  axios.get("/dish", {
    params: {
      dish_id: route.query.dish_id
    }
  }).then(res => {
    dish.value = res.data[0];
  })
})

function backBtn() {
  router.back()
}

function orderBtn(dish) {

}

function addBtn(dish) {

}
</script>

<style scoped>

.background {
  width: 100vw;
  height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #ffbb00;
  align-items: center;
}

.backContent {
  position: absolute;
  top:10px;
  left:20px;
}

.backBtn {
  background-color: #ff4d00;
  height: 50px;
  aspect-ratio: 1 / 1;
  border: none;
  border-radius: 100px;
  margin: 10px;
  font-size: 30px;
  color: #fff;
}

.dishImg {
  flex: 2;
  width: 90%;
  padding: 10px;
  border-radius: 20px;
}

.dishName {
  width: 100%;
  height: 50px;
  font-size: 30px;
  font-weight: bold;
  padding-left: 50px;
}

.dishPrice {
  width: 100%;
  height: 50px;
  font-size: 30px;
  font-weight: bold;
  padding-left: 50px;
  color: red;
}

.dishInfo {
  flex: 2;
  width: 80%;
  margin-bottom: 10px;
  font-size: 20px;
  background-color: #fff;
  border-radius: 5px;
}

.btnContainer {
  display: flex;
  flex-direction: row;
  flex: 0.5;
  margin-bottom: 10px;
  gap: 10px;
}

.orderBtn {
  flex: 1;
  border: none;
  border-radius: 50px;
  background-color: rgb(255 77 0);
  font-size: 25px;
  font-weight: bold;
  color: white;
}

.addBtn {
  flex: 3;
  width: 60vw;
  border: none;
  border-radius: 30px;
  background-color: #ff9100;
  font-size: 30px;
  font-weight: bold;
  color: white;
}
</style>