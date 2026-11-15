<template>
  <div class="background">
    <div class="mainContent">
      <router-view/>
    </div>
    <el-menu class="nav">
      <el-menu-item class="navContent" >
        <router-link :to="{name:'homePage'}" style="height: 100%;width: 100%" >主页</router-link>
      </el-menu-item>
      <el-menu-item class="navContent" >
        <router-link :to="{name:'agentPage'}" style="height: 100%;width: 100%" >AI助手</router-link>
      </el-menu-item>
      <el-menu-item class="navContent" >
        <router-link :to="{name:'userPage'}" style="height: 100%;width: 100%" >我的</router-link>
      </el-menu-item>
    </el-menu>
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