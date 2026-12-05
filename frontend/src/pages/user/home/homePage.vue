<template>
  <div class="background">
    <el-header style="height: 5vh;width: 100%;padding: 0">
      <el-input style="height: 100%;width: 80%;font-size: 20px" v-model="searchContent" :prefix-icon="Search"/>
      <el-button style="height: 100%;width: 20%;" ref="searchBtn" @click="search(searchContent)">搜索</el-button>
    </el-header>
    <el-row :gutter="10" class="classification">
      <el-col :span="6" v-for="(classification, i) in classifications" :key="i">
        <div class="classificationContent" @click="toFilteredDishPage(classification.id)">
          <el-text tag="p" class="classificationName">{{ classification.name }}</el-text>
        </div>
      </el-col>
    </el-row>
    <el-main style="padding: 0">
      <el-scrollbar>
        <div class="dishes" v-if="dishes">
          <el-card shadow="hover" :body-style="{padding:0}" class="dish" v-for="(dish,i) in dishes" :key="i" @click="toMenu(dish)">
            <el-image class="dishImg" :src="dish.image" alt=""/>
            <el-text tag="p" class="dishName">{{ dish.name }}</el-text>
          </el-card>
        </div>
        <div v-else class="dishes">
          暂无结果
        </div>
      </el-scrollbar>
    </el-main>
  </div>
</template>

<script setup>
import {ref, onMounted} from 'vue';
import {dishApi, classificationApi} from "../../../api/index.js"
import {useRouter} from 'vue-router'
import {useMerchantStore} from "../../../stores/useMerchantStore.js";
import {useClassificationStore} from "../../../stores/useClassificationStore.js";
import {Search} from "@element-plus/icons-vue"

const router = useRouter()
const merchantStore = useMerchantStore()
const classificationStore = useClassificationStore()
const searchContent = ref();
const dishes = ref([]);
const classifications = ref([])

onMounted(() => {
      dishApi.getDishAll().then((res) => {
        dishes.value = res.data;
      })
      classificationApi.getClassifications().then((res) => {
        classifications.value = res.data;
      })
    }
)

async function search(search_content) {
  if (!search_content || !search_content.trim()) {
    return
  }
  const res = await dishApi.searchDishByName(search_content.trim())
  dishes.value = res.data
}

function toMenu(dish) {
  merchantStore.merchant_id = dish.merchant_id
  router.push({
    name: "userMenuPage"
  })
}

function toFilteredDishPage(classification_id) {
  classificationStore.classification_id = classification_id
  router.push({
    name: "userFilteredDishPage"
  })
}
</script>


<style scoped>
.background {
  width: 100vw;
  height: 100%;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.classification {
  height: 20vh;
  width: 100%;
  padding: 5px;
}
.classificationContent {
  border-radius: 10px;
  background-color: #f1f1f1;
  margin-bottom: 10px;
}
.classificationName {
  height: 5vh;
  margin: 0;
  display: flex;
  justify-content: center;
  align-items: center;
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

.dishName {
  height:50px;
  font-size: 20px;
  font-family: kaiti;
  display: flex;
  justify-content: center;
  align-items: center;
}

.dishImg {
  flex: 1;
  width: 95%;
  border-radius: 10px;
}

</style>