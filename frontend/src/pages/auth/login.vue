<template>
  <el-container style="display: flex;flex-direction:column;height: 100%">
    <el-header>
      <el-button style="margin-top: 2vh" @click="router.push({name:'userHomePage'})">返回主页</el-button>
    </el-header>
    <el-main style="display: flex;flex-direction:column;justify-content: center;align-items: center;">
      <el-card style="width: 90%">
        <template #header>
          <div style="text-align: center;">
            <el-text style="font-size: 20px;font-weight: bolder;">{{ currentIdentity }}登录</el-text>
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
            <el-dropdown style="align-self: flex-end">
              <el-button>切换</el-button>
              <template #dropdown>
                <el-dropdown-item @click="currentIdentity = identities.user" v-if="currentIdentity !== identities.user">
                  用户
                </el-dropdown-item>
                <el-dropdown-item @click="currentIdentity = identities.merchant"
                                  v-if="currentIdentity !== identities.merchant">商家
                </el-dropdown-item>
                <el-dropdown-item @click="currentIdentity = identities.rider"
                                  v-if="currentIdentity !== identities.rider">骑手
                </el-dropdown-item>
              </template>
            </el-dropdown>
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
import {authApi} from "../../api/index.js";
import {ref} from "vue";
import {ElMessage} from "element-plus";

const identities = ref({user: "用户", merchant: "商家", rider: "骑手"});
const currentIdentity = ref(identities.value.user);
const userStore = useUserStore();
const router = useRouter();

const form = ref({
  phone: "",
  password: "",
})

function register() {
  router.push({
    name: "userRegisterPage"
  })
}

async function login() {
  switch (currentIdentity.value) {
    case identities.value.user:
      //用户登录请求
      const loginRes = await authApi.login(form.value.phone, form.value.password)
      const token = loginRes.data.access_token
      const user = loginRes.data.user
      userStore.setAuth(token, user)
      router.push({
        name: "userInfoPage"
      })
      ElMessage.success("用户登录成功")
      break;
    case identities.value.merchant:
      //商家登录请求
      ElMessage.success("商家登录成功")
      break;
    case identities.value.rider:
      //骑手登录请求
      ElMessage.success("骑手登录成功")
      break;
    default:
      ElMessage.error("身份错误")
  }

}

</script>

<style scoped>

</style>