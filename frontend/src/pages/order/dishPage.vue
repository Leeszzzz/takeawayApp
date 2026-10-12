<template>
  <div v-if="dish" class="background">
    <div class="backContent">
      <button class="backBtn" @click="backBtn">⬅</button>
    </div>
    <img class="dishImg" :src="'/images'+dish.image" alt=""/>
    <div class="dishName">{{dish.name}}</div>
    <div class="dishPrice">{{dish.price+"￥"}}</div>
    <div class="dishInfo">{{dish.info}}</div>
  </div>
</template>

<script setup>
import {useRoute,useRouter} from "vue-router";
import {onMounted, ref} from "vue";
import {dishApi} from "../../api/index.js";
import {useDishStore} from "../../stores/useDishStore.js";

const router = useRouter();
const dishStore = useDishStore()
const dish = ref()

onMounted(() => {
  dishApi.getDishById(dishStore.dish_id).then(res => {
    dish.value = res.data;
  })
})

function backBtn() {
  router.back()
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

</style>