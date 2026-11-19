<template>
  <el-container style="display: flex;flex-direction:column;height: 100%">
    <el-header>
      <el-button style="margin-top: 2vh" @click="router.push({name:'homePage'})">返回主页</el-button>
    </el-header>
    <el-main style="display: flex;flex-direction:column;justify-content: center;align-items: center;">
      <el-card style="width: 90%">
        <template #header>
          <div style="text-align: center;">
            <el-text style="font-size: 20px;font-weight: bolder">登 录</el-text>
          </div>
        </template>
        <el-form label-width="auto">
          <el-form-item label="手机号：">
            <el-input style="font-size: 15px;width: auto" v-model="form.phone"/>
          </el-form-item>
          <el-form-item label="密码：">
            <el-input style="font-size: 15px;width: auto" v-model="form.password" type="password"/>
          </el-form-item>
        </el-form>
        <template #footer>
          <div style="display: flex; justify-content: right; gap: 5vw;">
            <el-button @click="register">前往注册</el-button>
            <el-button @click="login">登录</el-button>
          </div>
        </template>
      </el-card>
    </el-main>
  </el-container>
</template>

<script setup>
import {useRouter} from "vue-router";
import {useUserStore} from "../../stores/useUserStore.js";
import {userApi} from "../../api/index.js";
import {ref} from "vue";

const userStore = useUserStore();
const router = useRouter();

const form = ref({
  phone: "",
  password: "",
})

function register() {
  router.push({
    name: "registerPage"
  })
}

async function login() {
  //登录请求
  const loginRes = await userApi.login(form.value.phone, form.value.password)
  const token = loginRes.data.access_token
  const user = loginRes.data.user
  userStore.setAuth(token, user)
  router.push({
    name: "userPage"
  })
}

</script>

<style scoped>

</style>