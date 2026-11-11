<template>
  <div class="background">
    <div class="header">
      <button style="flex:1;max-width: 20vw;border: none;font-size: 20px" @click="router.back()">返回</button>
    </div>
    <div class="body">
      <div class="infoContainer">
        <div>头像</div>
        <img :src="userStore.user.avatar" alt="未设置" style="display: block">
        <button @click="fileInput.click()">设置头像</button>
        <input ref="fileInput" type="file" accept="image/jpeg,image/png,image/webp" hidden @change="onChange">
      </div>
      <div class="infoContainer">
        <div>用户名</div>
        <input v-model="userInfoForm.name">
      </div>
      <div class="infoContainer">
        <div>地址</div>
        <input v-model="userInfoForm.address">
      </div>
      <div class="infoContainer">
        <div>手机号</div>
        <input v-model="userInfoForm.phone">
      </div>
      <button style="max-width: 40vw" @click="submitInfos()">保存信息</button>
    </div>
  </div>
</template>

<script setup>
import {useUserStore} from "../../stores/useUserStore.js";
import {ref} from "vue";
import {useRouter} from "vue-router";
import {userApi} from "../../api/index.js";

const userStore = useUserStore()
const router = useRouter();
const userInfoForm = ref({...userStore.user})
const fileInput = ref();

const onChange = async (e) => {
  const file = e.target.files?.[0]
  if (!file) return
  const formData = new FormData()
  formData.append('file', file)
  console.log(formData)
  const { data } = await userApi.uploadAvatar(formData)
  userStore.user.avatar = data.avatar
  e.target.value = ''
}

async function submitInfos(){
  const userInfoRes = await userApi.updateUserInfo(userInfoForm.value.name,userInfoForm.value.address,userInfoForm.value.phone)
  userStore.user.name = userInfoRes.data.name
  userStore.user.address = userInfoRes.data.address
  userStore.user.phone = userInfoRes.data.phone
}

async function setAvatar(){

}
</script>

<style scoped>
.background {
  display: flex;
  flex-direction: column;
  height: 100%;
  width: 100%;
}

.header {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.body {
  flex: 16;
  display: flex;
  flex-direction: column;
  padding-left: 10vw;
  font-size: 18px;
  gap: 5vh;
}

.footer {
  flex: 2;
  display: flex;
}
</style>