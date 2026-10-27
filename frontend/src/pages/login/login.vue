<template>
  <div class="background">
    <button class="returnHome" @click="router.push({name:'homePage'})">返回主页</button>
    <div class="loginContainer">
      <div class="title">登录</div>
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
        </table>
      </div>
      <div class="btnContainer">
        <button class="registerBtn" @click="register">注册</button>
        <button class="loginBtn" @click="login">登录</button>
      </div>
    </div>
  </div>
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