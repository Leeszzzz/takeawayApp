<template>
  <el-container class="mainContent">
    <el-main class="userInfoContent" v-if="userStore.isLoggedIn && userStore.user">
      <div class="userInfos">
        <div class="avatarContainer">
          <el-avatar style="height: 20vw;width: 20vw;" :src="userStore.user.avatar ?? null" alt="未找到图片信息"/>
        </div>
        <div class="infosContainer">
          <el-text class="info">昵称：{{ userStore.user.name }}</el-text>
          <el-text class="info">ID：{{ userStore.user.code }}</el-text>
          <el-text class="info">电话：{{ userStore.user.phone }}</el-text>
        </div>
      </div>
      <div class="settings">
        <div style="width:100%;display: flex;flex-direction: column;">
          <el-text class="setting">收货地址：{{ userStore.user.address }}</el-text>
          <el-text class="setting">个人信息：userInfo</el-text>
          <el-text class="setting">软件信息：softwareInfo</el-text>
        </div>
        <div
            style="width: 100%;display: flex;flex-direction: column;align-items: start;justify-content: start;gap: 10px;">
          <el-button @click="toOrderHistoryPage" style="height: 5vh;width: 50vw;align-self: center;">历史订单
          </el-button>
          <el-button @click="toDetailPage" style="height: 5vh;width: 50vw;align-self: center;">修改个人信息</el-button>
          <el-button @click="logout" style="height: 5vh;width: 50vw;align-self: center;">退出登录</el-button>
        </div>
      </div>
    </el-main>
    <div v-else class="beforeLogin">
      请先登录
    </div>
  </el-container>
</template>

<script setup>
import {onMounted, ref} from "vue";
import {useUserStore} from "../../../stores/useUserStore.js";
import {useRouter} from "vue-router"

const userStore = useUserStore();
const router = useRouter();

onMounted(async () => {
  if (!userStore.isLoggedIn) {
    router.push({
      name: "loginPage"
    });
  }
})

function logout() {
  userStore.logout();
  router.push({
    name: "loginPage"
  })
}

function toDetailPage() {
  router.push({
    name: "userDetailPage",
  })
}

function toOrderHistoryPage() {
  router.push({
    name: "userOrderHistoryPage",
  })
}

</script>

<style scoped>
.mainContent {
  display: flex;
  flex-direction: column;
  height: 100%;
  width: 100%;
}

.userInfoContent {
  height: 100%;
  width: 100%;
  display: flex;
  flex-direction: column;
}

.userInfos {
  display: flex;
  flex-direction: row;
  height: 20%;
  width: 100%;
}

.avatarContainer {
  height: 100%;
  width: 30%;
}

.infosContainer {
  width: 70%;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.info {
  color: black;
  font-size: 15px;
  padding: 1vw;
  display: block;
  align-self: start;
}

.settings {
  display: flex;
  flex-direction: column;
  height: 80%;
  width: 100%;
  justify-content: space-between;
  gap: 10px;
}

.setting {
  color: black;
  font-size: 15px;
  padding: 2vw;
  display: block;
  align-self: start;
}

.settings :deep(.el-button) {
  margin: 0;
}

* {
  justify-items: center;
  justify-content: center;
  align-items: center;
  align-content: center;
  text-align: center;
}
</style>