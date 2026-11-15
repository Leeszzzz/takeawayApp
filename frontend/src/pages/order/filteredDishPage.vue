<template>
  <div class="background">
    <el-header style="height: 5vh; padding: 0; display: flex">
      <el-button
          style="height: 100%; width: 15%"
          @click="router.push({ name: 'homePage' })">
        <el-icon><ArrowLeft /></el-icon>
      </el-button>
      <el-input
          v-model="searchContent"
          style="height: 100%; flex: 1; font-size: 20px"
          :prefix-icon="Search"/>

      <el-button style="height: 100%; width: 20%" @click="search(searchContent)">搜索</el-button>
    </el-header>

    <el-main style="padding: 0; flex: 1; overflow: hidden">
      <el-scrollbar>
        <div class="dishes" v-if="dishes.length > 0">
          <el-card
              shadow="hover"
              :body-style="{ padding: 0 }"
              class="dish"
              v-for="(dish, i) in dishes"
              :key="i"
              @click="toMenu(dish)">
            <el-image class="dishImg" :src="dish.image" alt="" />
            <el-text tag="p" class="dishName">{{ dish.name }}</el-text>
          </el-card>
        </div>
        <div v-else class="dishes">暂无结果</div>
      </el-scrollbar>
    </el-main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { dishApi } from '../../api/index.js'
import { useRouter } from 'vue-router'
import { useMerchantStore } from '../../stores/useMerchantStore.js'
import { useClassificationStore } from '../../stores/useClassificationStore.js'
import { Search, ArrowLeft } from '@element-plus/icons-vue'

const router = useRouter()
const merchantStore = useMerchantStore()
const classificationStore = useClassificationStore()
const searchContent = ref('')
const dishes = ref([])

onMounted(async () => {
  const res = await dishApi.getDishByClassificationId(classificationStore.classification_id)
  dishes.value = res.data
})

async function search(search_content) {
  if (!search_content || !search_content.trim()) return
  const res = await dishApi.searchDishByName(search_content.trim())
  dishes.value = res.data
}

function toMenu(dish) {
  merchantStore.merchant_id = dish.merchant_id
  router.push({ name: 'menuPage' })
}
</script>

<style scoped>
.background {
  width: 100%;
  height: 100vh;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.dishes {
  column-count: 2;
  column-gap: 2%;
  width: 100%;
}

.dish {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  break-inside: avoid;
  -webkit-column-break-inside: avoid;
  margin-bottom: 2%;
  border-radius: 10px;
}

.dishImg {
  flex: 1;
  width: 95%;
  border-radius: 10px;
}

.dishName {
  height: 50px;
  font-size: 20px;
  font-family: kaiti;
  margin: 0;
  display: flex;
  justify-content: center;
  align-items: center;
}
</style>