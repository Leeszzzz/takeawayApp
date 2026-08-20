<template>
  <div class="background">
    <div class="itemContent">
      <div class="item"
      v-for="(item,i) in items"
      :key="i">
        {{item}}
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

const route = useRoute()
const items = ref()

onMounted(() => {

})
</script>

<style scoped>

</style>