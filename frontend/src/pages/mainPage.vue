<template>
  <div class="background">
    <div class="mainContent">
      <router-view/>
    </div>
    <el-menu class="nav">
      <el-menu-item class="navContent">
        <router-link :to="{name:'homePage'}" style="height: 100%;width: 100%">主页</router-link>
      </el-menu-item>
      <el-button style="width: 18vw;height: 18vw; border: none; padding: 10px;" @click="router.push({name:'agentPage'})">
        <div style="display: flex; flex-direction: column; gap: 8px;">
          <img :src="aiIcon" alt="AI" style="width: 40px; height: 40px; object-fit: contain;"/>
          <el-text>AI助手</el-text>
        </div>
      </el-button>
      <el-menu-item class="navContent">
        <router-link :to="{name:'userPage'}" style="height: 100%;width: 100%">我的</router-link>
      </el-menu-item>
    </el-menu>
  </div>
</template>

<script setup>
import {useRouter} from "vue-router";
import aiIcon from "../assets/ai-icon.png";

const router = useRouter();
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