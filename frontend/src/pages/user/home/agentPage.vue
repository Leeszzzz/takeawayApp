<template>
  <el-container class="background">
    <el-header class="top-bar">
      <el-button @click="historyShowChange">消息历史</el-button>
      <el-text tag="p" style="color: black">
        {{ current_chat_id === -1 ? "新对话" : titles.find(title => title.id === current_chat_id)?.name }}
      </el-text>
    </el-header>
    <el-divider style="margin: 0"/>
    <el-main class="chatContent">
      <el-scrollbar class="messageContent" v-if="messages.length">
        <div v-for="(message,i) in messages" :key="i">
          <el-text v-if="message.type === 'reasoning_content'" class="ReasoningMessage">
            {{ message.content }}
          </el-text>
          <el-text v-else-if="message.type === 'content'" v-html="renderMd(message.content)" class="AIMessage"/>
          <el-text v-else-if="message.type === 'tool_calls'" class="toolMessage">
            调用工具 {{ message.content }}
          </el-text>
<!--          <el-text v-else-if="message.type === 'tool_return'" class="toolMessage">-->
<!--            工具返回 {{ message.content }}-->
<!--          </el-text>-->
          <el-text v-else-if="message.type === 'human'" class="humanMessage">
            {{ message.content }}
          </el-text>
        </div>
      </el-scrollbar>
      <el-text v-else class="noneContent">
        发送新消息以开启对话
      </el-text>
      <div class="textareaContent">
        <el-input type="textarea" class="textarea" v-model="humanMsg"/>
        <el-button class="sendBtn" @click="sendMsg" :disabled="isSending" @keydown="onKeydown">发送</el-button>
      </div>
    </el-main>
  </el-container>
  <el-drawer v-model="historyShow" size="80%" direction="ltr" class="historyContent" :with-header="false">
    <div style="display: flex;flex-direction: column;justify-content: space-between;height: 100%;">
      <div class="titleContent">
        <div class="titleNameContent" v-for="(title,i) in titles" :key="i">
          <el-text class="titleName" @click="changeChat(title)">
            {{ title.name }}
          </el-text>
          <el-dropdown>
            <el-button>编辑</el-button>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item @click="updateTitle(title)">设置标题</el-dropdown-item>
                <el-dropdown-item @click="generateTitle(title)">重新生成</el-dropdown-item>
                <el-dropdown-item @click="archiveTitle(title)">归档</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </div>
      <div>
        <el-button @click="historyShow = false" style="margin:2vh">返回</el-button>
        <el-button @click="newChat" style="margin:2vh">新对话</el-button>
      </div>
    </div>
  </el-drawer>
</template>

<script setup>
import {onMounted, reactive, ref, computed, toRef} from "vue";
import {chatApi, agentApi} from "../../../api/index.js";
import {useUserStore} from "../../../stores/useUserStore.js";
import {ElMessage, ElMessageBox} from "element-plus";
import DOMPurify from "dompurify";
import {marked} from "marked";

const userStore = useUserStore()
const messages = ref([])
const humanMsg = ref()
const titles = ref([])
const current_chat_id = ref(null)
const historyShow = ref(false)
const isSending = ref(false)
const isGeneratingTitle = ref(false)

onMounted(async () => {
  const chatRes = await chatApi.getChats()
  titles.value = chatRes.data
  if (titles.value.length > 0) {
    current_chat_id.value = titles.value[0].id
    const res = await agentApi.getMessagesByChatId(current_chat_id.value)
    messages.value = res.data
  } else {
    //开启新会话
    newChat()
  }
})

function addContent(messages, type, data) {
  if ((messages.value.length === 0 || messages.value.at(-1).type !== type) && type !== "") {
    messages.value.push({
      type: type,
      content: ""
    })
  }
  messages.value.at(-1).content += data
}

async function sendMsg() {
  let isNewChat = true
  if (current_chat_id.value !== -1) {
    isNewChat = false
  }
  isSending.value = true
  if (!humanMsg.value) {
    ElMessage.info("发送内容不能为空")
    isSending.value = false
    return
  }
  //若为新对话
  if (current_chat_id.value === -1 && isNewChat) {
    const chatCreateRes = await chatApi.createChat(humanMsg.value.slice(0, 50))
    const newTitle = chatCreateRes.data
    titles.value.unshift(newTitle)
    current_chat_id.value = newTitle.id
  }
  // 并入用户消息
  messages.value.push({
    type: "human",
    content: humanMsg.value
  })
  await agentApi.streamChat({
        msg: humanMsg.value,
        chat_id: current_chat_id.value
      },
      userStore.token,
      {
        async onopen() {
          humanMsg.value = ""
        },
        async onmessage(event) {
          addContent(messages, event.event, event.data)
        },
        async onclose() {
          isSending.value = false
          if (isNewChat) {
            const titleNameRes = await chatApi.generateAndUpdateChatName(current_chat_id.value)
            const newTitle = titleNameRes.data
            titles.value[titles.value.findIndex(title => title.id === newTitle.id)] = newTitle
          }
        }
      }
  )
}

function onKeydown(e) {
  if (e.key !== 'Enter') return
  // 不拦截输入法
  if (e.isComposing || e.keyCode === 229) return
  // Shift+Enter换行
  if (e.shiftKey) return
  // 阻止默认换行
  e.preventDefault()
  if (isSending.value) return
  sendMsg()
}

async function changeChat(title) {
  const res = await agentApi.getMessagesByChatId(title.id)
  messages.value = res.data
  current_chat_id.value = title.id
  historyShowChange()
}

function historyShowChange() {
  historyShow.value = !historyShow.value
}

async function updateTitle(title) {
  const {value: newTitleName} = await ElMessageBox.prompt("请输入新标题名称", "修改标题", {
    confirmButtonText: "确定",
    cancelButtonText: "取消",
    inputValidator: (value) => {
      if (!value || !value.trim()) {
        return "标题不能为空";
      }
      return true;
    }
  })
  ElMessage.success(newTitleName)
  const res = await chatApi.updateChatName(title.id, newTitleName)
  const newTitle = res.data
  titles.value[titles.value.findIndex(title => title.id === newTitle.id)] = newTitle
}

async function generateTitle(title) {
  isGeneratingTitle.value = true
  const res = await chatApi.generateAndUpdateChatName(title.id)
  const newTitle = res.data
  titles.value[titles.value.findIndex(title => title.id === newTitle.id)] = newTitle
  isGeneratingTitle.value = false
}

async function archiveTitle(title) {
  const res = await chatApi.archiveChat(title.id)
  if (res.status !== 200) {
    alert("error")
    return;
  }
  const archivedIndex = titles.value.findIndex(t => t.id === title.id)
  titles.value.splice(archivedIndex, 1)
  if (current_chat_id.value === title.id) {
    current_chat_id.value = -1
    messages.value = []
  }
}

function newChat() {
  historyShow.value = false
  current_chat_id.value = -1
  messages.value = []
}
// 渲染MD格式
const mdCache = new Map()

function renderMd(content) {
  if (!content) return ''
  if (mdCache.has(content)) return mdCache.get(content)
  const html = DOMPurify.sanitize(marked.parse(content))
  mdCache.set(content, html)
  return html
}
</script>

<style scoped>
.background {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  padding: 0;
}

.top-bar {
  display: flex;
  width: 100%;
  flex-direction: row;
  align-items: center;
  justify-content: center;
  gap: 10vw;
  padding: 0;
}

.historyContent {
  background-color: #ffb600;
  display: flex;
  flex-direction: column;
  position: absolute;
  height: 100%;
  width: 65%;
  left: 0;
  top: 0;
}

.titleContent {
  flex: 10;
  display: flex;
  flex-direction: column;
  width: 100%;
  gap: 5px;
  overflow-y: auto;
}

.titleNameContent {
  height: 5vh;
  padding: 5px;
  display: flex;
  flex-direction: row;
  justify-content: space-between;
  align-items: center;
  background-color: rgb(39 39 39 / 0.16);
  border-radius: 10px;
}

.titleName {
  flex: 0 1 auto;
  max-width: 24ch;
  font-size: 15px;
  color: black;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  padding: 5px 10px;
}

.chatContent {
  height: 100%;
  width: 100%;
  display: flex;
  flex-direction: column;
  min-height: 0;
  padding: 0;
}

.messageContent {
  flex: 10;
  width: 100%;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
  overflow-x: hidden;
  min-height: 0;
}

.ReasoningMessage {
  display: block;
  text-align: left;
  margin-left: 10px;
  border-radius: 10px;
}

.AIMessage {
  display: block;
  text-align: left;
  margin: 10px;
  padding: 10px;
  background-color: #f1f1f1;
  border-radius: 10px;
  color: black;
  font-size: 15px;
}

.toolMessage {
  display: flex;
  text-align: left;
  margin: 10px;
  padding: 2px;
  background-color: rgb(255 255 255 / 0.4);
}

.humanMessage {
  display: block;
  text-align: left;
  margin: 10px;
  padding: 10px;
  background-color: #cacaca;
  border-radius: 10px;
  color: black;
  font-size: 15px;
}

.noneContent {
  flex: 10;
  width: 100%;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
  overflow-x: hidden;
}

.textareaContent {
  flex: 1;
  display: flex;
  flex-direction: row;
  width: 100%;
  height: 10%;
}

.textarea {
  flex: 4;
  font-size: 20px;
  border: none;
}

.sendBtn {
  height: 100%;
  width: 20%;
}
</style>