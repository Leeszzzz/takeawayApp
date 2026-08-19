<template>
  <div class="mainContent">
    <div class="userInfos">
      <div class="avatarContainer">
        <img class="avatar" src="../../../public/favicon.svg" alt=""/>
      </div>
      <div class="infosContainer">
        <div class="info">昵称：{{}}</div>
        <div class="info">ID：{{}}</div>
        <div class="info">电话：{{}}</div>
      </div>
    </div>
    <div class="settings">
      <div class="setting">收货地址</div>
      <div class="setting">个人信息</div>
      <div class="setting">软件信息</div>
    </div>
  </div>
</template>

<script setup>

</script>

<style scoped>
.mainContent {
  display: flex;
  flex-direction: column;
  height: 100%;
  width: 100%;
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