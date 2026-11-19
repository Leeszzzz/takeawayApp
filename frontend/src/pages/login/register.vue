<template>
  <el-container style="display: flex;flex-direction:column;height: 100%">
    <el-header>
      <el-button style="margin-top: 2vh" @click="router.push({name:'homePage'})">返回主页</el-button>
    </el-header>
    <el-main style="display: flex;flex-direction:column;justify-content: center;align-items: center;">
      <el-card style="width: 90%">
        <template #header>
          <div style="text-align: center;">
            <el-text style="font-size: 20px;font-weight: bolder">注 册</el-text>
          </div>
        </template>
        <el-form label-width="auto">
          <el-form-item label="手机号：">
            <el-input style="font-size: 15px;width: auto" v-model="form.phone"/>
          </el-form-item>
          <el-form-item label="密码：">
            <el-input style="font-size: 15px;width: auto" v-model="form.password" type="password"/>
          </el-form-item>
          <el-form-item label="确认密码：">
            <el-input style="font-size: 15px;width: auto" v-model="form.confirmPassword" type="password"/>
          </el-form-item>
        </el-form>
        <template #footer>
          <div style="display: flex; justify-content: right; gap: 5vw;">
            <el-button @click="login">前往登录</el-button>
            <el-button @click="register">注册</el-button>
          </div>
        </template>
      </el-card>
    </el-main>
  </el-container>
</template>

<script setup>
import {useRouter} from "vue-router";
import {ref} from "vue";
import {useUserStore} from "../../stores/useUserStore.js";
import {userApi} from "../../api/index.js";

const router = useRouter();
const form = ref({
  phone: "",
  password: "",
  confirmPassword: "",
})

function checkPassword(password) {
  if (password.length < 8) {
    alert("密码长度必须大于8位")
    return false;
  }
  //其他条件
  return true;
}

async function register() {
  if (form.value.password !== form.value.confirmPassword) {
    alert("输入的两次密码必须相同!")
    return;
  }
  if (!checkPassword(form.value.password)) {
    return;
  }
  //注册请求
  const registerRes = await userApi.register(form.value.phone,form.value.password)
  //注册完后重新登录
  router.push({
    name: "loginPage"
  })
}

function login() {
  router.push({
    name: "loginPage"
  })
}

</script>

<style scoped>

</style>