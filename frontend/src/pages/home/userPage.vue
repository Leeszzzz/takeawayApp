<template>
  <div class="mainContent">
    <div class="userInfoContent" v-if="userInfo">
      <div class="userInfos">
        <div class="avatarContainer">
          <img class="avatar" :src="'/images'+userInfo.avatar" alt="未找到图片信息"/>
        </div>
        <div class="infosContainer">
          <div class="info">昵称：{{ userInfo.name }}</div>
          <div class="info">ID：{{ userInfo.code }}</div>
          <div class="info">电话：{{ userInfo.phone }}</div>
        </div>
      </div>
      <div class="settings">
        <div class="setting">收货地址：{{userInfo.address}}</div>
        <div class="setting">个人信息：userInfo</div>
        <div class="setting">软件信息：softwareInfo</div>
      </div>
    </div>
    <div v-else class="beforeLogin">
      请先登录
    </div>
  </div>
</template>

<script setup>
import {ref} from "vue";

const userInfo = ref(null)

//硬编码测试
userInfo.value = {
  id: 2,
  code: 10002,
  name: "testName",
  address: "testAddress",
  phone: "testPhone",
  avatar: null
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
}

.setting {
  display: flex;
  padding: 3%;
}

* {
  justify-items: center;
  justify-content: center;
  align-items: center;
  align-content: center;
  text-align: center;
}
</style>