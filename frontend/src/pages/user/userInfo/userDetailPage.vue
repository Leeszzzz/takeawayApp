<template>
  <el-container>
    <el-header>
      <el-button style="margin-top: 2vh" @click="router.back()">返回</el-button>
    </el-header>

    <el-divider style="margin: 0"/>

    <el-main>
      <el-form label-width="auto">
        <div class="infoContainer"
             style="padding: 20px;display: flex;flex-direction:column;gap: 2vh;align-items: center;">
          <el-avatar :src="userStore.user.avatar" style="height: 20vw;width: 20vw;">
            <img src="https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png" alt=""/>
          </el-avatar>
          <el-upload
              action="#"
              :show-file-list="false"
              :auto-upload="false"
              :on-change="handleFileChange"
              accept="image/jpeg,image/png,image/webp">
            <el-button style="max-width: 20vw">设置头像</el-button>
          </el-upload>
          <el-dialog v-model="cropperVisible" title="裁剪头像" width="90vw" destroy-on-close>
            <div style="height: 50vh; width: 80vw">
              <vue-cropper
                  ref="cropperRef"
                  :img="sourceImage"
                  :auto-crop="true"
                  :fixed="true"
                  :fixed-number="[1, 1]"
                  :center-box="true"
                  :info="false"/>
            </div>
            <template #footer>
              <el-button @click="cropperVisible = false">取消</el-button>
              <el-button type="primary" @click="confirmCrop">确认裁剪并上传</el-button>
            </template>
          </el-dialog>
        </div>
        <el-form-item label="用户名">
          <el-input v-model="userInfoForm.name"/>
        </el-form-item>
        <el-form-item label="地址">
          <el-input v-model="userInfoForm.address"/>
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="userInfoForm.phone"/>
        </el-form-item>

        <el-button @click="submitInfos()">保存信息</el-button>
      </el-form>
    </el-main>

  </el-container>
</template>

<script setup>
import {useUserStore} from "../../../stores/useUserStore.js";
import {ref} from "vue";
import {useRouter} from "vue-router";
import {userApi} from "../../../api/index.js";
import {VueCropper} from 'vue-cropper'
import 'vue-cropper/dist/index.css'
import {ElMessage} from 'element-plus'

const userStore = useUserStore()
const router = useRouter();
const userInfoForm = ref({...userStore.user})
const cropperVisible = ref(false)
const sourceImage = ref('')
const cropperRef = ref()

const handleFileChange = (uploadFile) => {
  const file = uploadFile.raw
  if (!file) return

  const validTypes = ['image/jpeg', 'image/png', 'image/webp']
  if (!validTypes.includes(file.type)) {
    ElMessage.error('仅支持 JPG / PNG / WEBP 格式')
    return
  }
  if (file.size > 5 * 1024 * 1024) {
    ElMessage.error('图片大小不能超过 5MB')
    return
  }

  const reader = new FileReader()
  reader.onload = (e) => {
    sourceImage.value = e.target.result
    cropperVisible.value = true
  }
  reader.readAsDataURL(file)
}

const confirmCrop = () => {
  cropperRef.value.getCropBlob(async (blob) => {
    const formData = new FormData()
    formData.append('file', blob, 'avatar.jpg')

    const {data} = await userApi.uploadAvatar(formData)
    userStore.setUser(data)
    cropperVisible.value = false
    ElMessage.success('头像上传成功')
  })
}

async function submitInfos() {
  const userInfoRes = await userApi.updateUserInfo(userInfoForm.value.name, userInfoForm.value.address, userInfoForm.value.phone)
  userStore.user.name = userInfoRes.data.name
  userStore.user.address = userInfoRes.data.address
  userStore.user.phone = userInfoRes.data.phone
}
</script>

<style scoped>

</style>