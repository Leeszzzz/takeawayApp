<template>
  <div class="background">
    <div class="mainContent">
      <router-view/>
    </div>
    <el-button-group class="nav">
      <el-button style="height:100%;flex:2;" @click=toHomePage()>
        <div style="height:100%;flex:2;display: flex;flex-direction: column;gap: 8px;">
          <el-icon :size="30">
            <house/>
          </el-icon>
          <el-text>主页</el-text>
        </div>
      </el-button>
      <el-button style="width: 18vw;height: 18vw; border: none; padding: 10px;" @click=toAgentPage()>
        <div style="display: flex; flex-direction: column; gap: 8px;">
          <img :src="aiIcon" alt="AI" style="width: 40px; height: 40px; object-fit: contain;"/>
          <el-text>AI助手</el-text>
        </div>
      </el-button>
      <el-button style="height:100%;flex:2;" @click=toUserPage()>
        <div style="height:100%;flex:2;display: flex;flex-direction: column;gap: 8px;">
          <el-icon :size="30">
            <user/>
          </el-icon>
          <el-text>我的</el-text>
        </div>
      </el-button>
    </el-button-group>
  </div>
</template>

<script setup>
import {useRouter} from "vue-router";
import aiIcon from "../../assets/ai-icon.png";
import {onMounted} from "vue";

const router = useRouter();

onMounted(async () => {

})

function toHomePage(){
  router.push({
    name: "userHomePage",
  })
}

function toAgentPage(){
  router.push({
    name: "userAgentPage",
  })
}

function toUserPage(){
  router.push({
    name: "userInfoPage",
  })
}
</script>

<style scoped>
.background {
  width: 100vw;
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.mainContent {
  height: 90%;
  width: 100%;
  display: flex;
}

.nav {
  width: 100vw;
  height: 10%;
  display: flex;
  flex-direction: row;
  gap: 1%;
}

.navContent {
  height: 90%;
  flex: 1;
  border-radius: 10px;
}

.navContent :deep(a) {
  text-decoration: none;
  color: inherit;
}

* {
  justify-content: center;
  align-items: center;
  align-content: center;
  text-align: center;
}
</style>