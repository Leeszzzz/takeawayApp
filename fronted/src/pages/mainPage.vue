<template>
  <div class="background">
    <div class="mainContent">
      <router-view/>
    </div>
    <div class="nav">
      <router-link class="navContent" :to="{name:'homePage'}" >主页</router-link>
      <router-link class="navContent" :to="{name:'agentPage'}" >AI助手</router-link>
      <router-link class="navContent" :to="{name:'userPage'}" >我的</router-link>
    </div>
  </div>
</template>

<script setup>

</script>


<style scoped>
.background {
  width: 100vw;
  height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #ffa600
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
  background-color: #ffbb00;
  border-radius: 10px;
}

* {
  justify-content: center;
  align-items: center;
  align-content: center;
  text-align: center;
}
</style>