<template>
  <div class="background">
    <button class="returnHome" @click="router.push({name:'homePage'})">返回主页</button>
    <div class="loginContainer">
      <div class="title">注册</div>
      <div class="loginForm">
        <table class="loginTable">
          <tr>
            <td>手机号：</td>
            <td><input class="phone" v-model="form.phone"></td>
          </tr>
          <tr>
            <td>密码：</td>
            <td><input class="password" v-model="form.password"></td>
          </tr>
          <tr>
            <td>确认密码：</td>
            <td><input class="password" v-model="form.confirmPassword"></td>
          </tr>
        </table>
      </div>
      <div class="btnContainer">
        <button class="loginBtn" @click="login">返回登录</button>
        <button class="registerBtn" @click="register">注册</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import {useRouter} from "vue-router";
import {ref} from "vue";
import {useUserStore} from "../../stores/useUserStore.js";
import {userApi} from "../../api/index.js";

const router = useRouter();
const userStore = useUserStore();
const form = ref({
  phone: "",
  password: "",
  confirmPassword: "",
})
const confirmPassword = ref("")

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
.returnHome {
  position: absolute;
  top: 40px;
  left: 20px;
  background-color: #ff4d00;
  border-radius: 100px;
  border: none;
  padding: 20px;
  color: white;
  font-size: 18px;
  font-weight: bolder;
}

.background {
  height: 100vh;
  width: 100vw;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background-color: #ffb600;
}

.loginContainer {
  padding: 20px 10px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background-color: #ff9100;
  gap: 20px;
  border-radius: 10px;
}

.title {
  font-size: 20px;
  font-weight: bolder;
  color: white;
}

.loginForm {
  display: flex;
  flex-direction: column;
}

.loginTable {

}

.phone {
  border: none;
  height: 25px;
  font-size: 18px;
}

.password {
  border: none;
  height: 25px;
  font-size: 18px;
}

.btnContainer {
  width: 100%;
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
  gap: 15%;
}

.registerBtn,
.loginBtn {
  border: none;
  background-color: #ff6a00;
  padding: 10px 20px;
  font-size: 18px;
  border-radius: 10px;
  color: white;
  white-space: nowrap;
}
</style>