<template>
  <el-container v-if="dish">
    <el-header>
      <el-button style="margin-top: 2vh" @click="backBtn">返回</el-button>
    </el-header>
    <el-divider style="margin: 0"/>
    <el-main style="display: flex;flex-direction: column;flex:1;justify-content: center;align-items: center;">
      <el-image style="height: 60vw;width: 80vw" fit="cover" :src="dish.image" alt=""/>
      <div style="width: 100%;display: flex;flex-direction: column;">
        <div style="display: flex;flex-direction: column;padding: 5vw">
          <el-text style="width: 80%;font-size: 25px;font-weight: bolder;color: black">{{ dish.name }}</el-text>
          <el-text style="width: 80%;font-size: larger;font-weight: bolder;color: red">{{ dish.price + "￥" }}</el-text>
        </div>
        <el-divider style="margin: 0"/>
        <el-text style="width: 80%;font-size: larger;margin: 5vw">{{ dish.info }}</el-text>
      </div>
    </el-main>
  </el-container>
</template>

<script setup>
import {useRoute, useRouter} from "vue-router";
import {onMounted, ref} from "vue";
import {dishApi} from "../../../api/index.js";
import {useDishStore} from "../../../stores/useDishStore.js";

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
</style>