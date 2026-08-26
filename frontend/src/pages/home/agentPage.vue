<template>
  <div class="background">
    <div class="messageContent" v-if="state">
      <div class="ReasoningMessage">思考消息</div>
      <div class="AIMessage">AI消息</div>
      <div class="toolMessage">工具消息</div>
      <div class="AIMessage">AI消息</div>
      <div class="humanMessage">人类消息</div>
      <div class="AIMessage">AI消息</div>
      <div v-for="(message,i) in state['messages']" :key="i">
        <div v-if="message.type==='ai'&& message.additional_kwargs['reasoning_content'].length > 0"
             class="ReasoningMessage">
          {{ message.additional_kwargs["reasoning_content"] }}
        </div>
        <div v-else-if="message.type === 'ai'" class="AIMessage">
          {{ message.content }}
        </div>
        <div v-else-if="message.type === 'tool'" class="toolMessage">
          {{ message.content }}
        </div>
        <div v-else-if="message.type === 'human'" class="humanMessage">
          {{ message.content }}
        </div>
        <div v-else>
          {{ message }}
        </div>
      </div>
    </div>
    <div class="textareaContent">
      <textarea class="textarea" v-model="msg"/>
      <button class="sendBtn" @click="sendMsg">发送</button>
    </div>
  </div>
</template>

<script setup>
import {onMounted, ref} from "vue";
import axios from "axios";
import {fetchEventSource} from "@microsoft/fetch-event-source";

const state = ref([])
const msg = ref()

onMounted(async () => {

})

async function sendMsg() {
  await fetchEventSource("/agent/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({msg: msg.value}),
        onmessage(event) {
          console.log(event.event)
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
  flex-direction: column;
}

.messageContent {
  flex: 1;
  width: 100%;
  display: flex;
  flex-direction: column;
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