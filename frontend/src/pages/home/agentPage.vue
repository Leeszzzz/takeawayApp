<template>
  <div class="background">
    <div class="historyContent" v-if="1">
      <div class="buttonContent">
        <button style="height: 5vh;width: 15vw;margin: 10px;border: none">←</button>
      </div>
      <div class="titleContent">
        <div class="titleName" v-for="(title,i) in titles" :key="i">
          {{ title.name }}
        </div>
      </div>
    </div>
    <div class="chatContent">
      <div class="messageContent" v-if="messages">
        <div v-for="(message,i) in messages" :key="i">
          <div v-if="message.type === 'reasoning_content'" class="ReasoningMessage">
            {{ message.content }}
          </div>
          <div v-else-if="message.type === 'content'" class="AIMessage">
            {{ message.content }}
          </div>
          <div v-else-if="message.type === 'tool_calls' || message.type === 'tool_return'" class="toolMessage">
            {{ message.content }}
          </div>
          <div v-else-if="message.type === 'human'" class="humanMessage">
            {{ message.content }}
          </div>
        </div>
      </div>
      <div class="textareaContent">
        <textarea class="textarea" v-model="humanMsg"/>
        <button class="sendBtn" @click="sendMsg">发送</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import {onMounted, ref} from "vue";
import axios from "axios";
import {fetchEventSource} from "@microsoft/fetch-event-source";

const messages = ref([])
const humanMsg = ref()
const titles = ref([])
const current_chat_id = ref(null)
const user_id = 2

onMounted(async () => {
  const chatRes = await axios.get("/chat", {
    params: {
      user_id: user_id
    }
  })
  titles.value = chatRes.data
  if (titles.value.length > 0) {
    current_chat_id.value = titles.value[0].id
    const res = await axios.get(`/agent/messages/${current_chat_id.value}`)
    messages.value = res.data
  } else {
    //开启新会话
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
  if (!humanMsg.value) {
    alert("发送内容不能为空")
    return
  }
  messages.value.push({
    type: "human",
    content: humanMsg.value
  })
  await fetchEventSource("/agent/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          msg: humanMsg.value,
          user_id: user_id,
          thread_id: current_chat_id.value
        }),
        async onopen() {
          humanMsg.value = ""
        },
        onmessage(event) {
          addContent(messages, event.event, event.data)
          console.log(event.data)
        }
      }
  )
}
</script>

<style scoped>
.background {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: row;
}

.historyContent {
  background-color: #fff;
  display: flex;
  flex-direction: column;
  position: absolute;
  height: 100%;
  width: 65%;
  left: 0;
  top: 0;
}

.buttonContent {
  flex: 1;
}

.titleContent {
  flex: 10;
  display: flex;
  flex-direction: column;
  width: 100%;
  gap: 5px;
  overflow-y: auto;

}

.titleName {

}

.chatContent {
  height: 100%;
  width: 100%;
  display: flex;
  flex-direction: column;
}

.messageContent {
  flex: 1;
  width: 100%;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
  overflow-x: hidden;
}

.ReasoningMessage {
  align-self: flex-start;
  text-align: start;
  margin-left: 10px;
  color: white;
  border-radius: 10px;
}

.AIMessage {
  align-self: flex-start;
  text-align: start;
  margin: 10px;
  padding: 10px;
  background-color: #f1f1f1;
  border-radius: 10px;
}

.toolMessage {
  align-self: flex-start;
  text-align: start;
  margin: 10px;
  padding: 2px;
  background-color: rgb(255 255 255 / 0.4);
}

.humanMessage {
  align-self: flex-end;
  text-align: start;
  margin: 10px;
  padding: 10px;
  background-color: #f1f1f1;
  border-radius: 10px;
}

.textareaContent {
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
  flex: 1;
  border: none;
}
</style>