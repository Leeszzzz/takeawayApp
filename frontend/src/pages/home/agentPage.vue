<template>
  <div class="background">
    <div class="messageContent" v-if="state">
      <div class="AIMessage">AI消息</div>
      <div class="toolMessage">工具消息</div>
      <div class="AIMessage">AI消息</div>
      <div class="humanMessage">人类消息</div>
      <div class="AIMessage">AI消息</div>
      <div v-for="(message,i) in state['messages']" :key="i">
        <div v-if="message.type === 'AIMessage'" class="AIMessage">
          {{message.content}}
        </div>
        <div v-else-if="message.type === 'ToolMessage'" class="toolMessage">
          {{message.content}}
        </div>
        <div v-else-if="message.type === 'HumanMessage'" class="humanMessage">
          {{message.content}}
        </div>
      </div>
    </div>
    <div class="textareaContent">
      <textarea class="textarea"/>
      <button class="sendBtn">发送</button>
    </div>
  </div>
</template>

<script setup>
import {onMounted, ref} from "vue";
import axios from "axios";

const state = ref()

onMounted(async() => {
  state.value = await axios.get(`/agent/chat`)
})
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

.AIMessage {
  align-self: flex-start;
  margin: 10px;
  padding: 10px;
  background-color: #f1f1f1;
  border-radius: 10px;
}

.toolMessage {
  align-self: flex-start;
  margin: 10px;
  padding: 2px;
  background-color: rgb(255 255 255 / 0.4);
}

.humanMessage {
  align-self: flex-end;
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