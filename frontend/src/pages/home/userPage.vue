<template>
  <div class="mainContent">
    <div class="userInfoContent" v-if="userStore.isLoggedIn && userStore.user">
      <div class="userInfos">
        <div class="avatarContainer">
          <img class="avatar" :src="userStore.user.avatar ?? null" alt="未找到图片信息"/>
        </div>
        <div class="infosContainer">
          <div class="info">昵称：{{ userStore.user.name }}</div>
          <div class="info">ID：{{ userStore.user.code }}</div>
          <div class="info">电话：{{ userStore.user.phone }}</div>
        </div>
      </div>
      <div class="settings">
        <div class="setting">收货地址：{{ userStore.user.address }}</div>
        <div class="setting">个人信息：userInfo</div>
        <div class="setting">软件信息：softwareInfo</div>
        <button @click="toOrderHistoryPage" style="height: 5vh;width: 50vw;border: none;align-self: center;">历史订单</button>
        <button @click="toInfoPage" style="height: 5vh;width: 50vw;border: none;align-self: center;">修改个人信息</button>
        <button @click="logout" style="height: 5vh;width: 50vw;border: none;align-self: center;">退出登录</button>
      </div>
    </div>
    <div v-else class="beforeLogin">
      请先登录
    </div>
  </div>
</template>

<script setup>
import {onMounted, ref} from "vue";
import {useUserStore} from "../../stores/useUserStore.js";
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

function toInfoPage() {
  router.push({
    name: "userInfoPage",
  })
}

function toOrderHistoryPage() {
  router.push({
    name: "orderHistoryPage",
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
  padding-top: 10%;
  padding-bottom: 10%;
}

.avatarContainer {
  height: 100%;
  width: 30%;
  padding: 3%;
}

.avatar {
  max-width: 20vw;
}

.infosContainer {
  width: 70%;
  display: flex;
  flex-direction: column;
  padding: 3%;
  align-items: flex-start;
}

.info {
  display: flex;
  flex: 1;
}

.settings {
  display: flex;
  flex-direction: column;
  height: 80%;
  width: 100%;
  align-items: flex-start;
  justify-content: flex-start;
  gap: 10px;
}

.setting {
  display: flex;
  height: 5vh;
  padding-left: 3%;
}

* {
  justify-items: center;
  justify-content: center;
  align-items: center;
  align-content: center;
  text-align: center;
}
</style>