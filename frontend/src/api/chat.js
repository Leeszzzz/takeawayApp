import request from "./request.js";

export function getChats() {
    return request.get("/chat");
}

export function createChat(name) {
    return request.post("/chat/create", {
        name: name
    });
}

export function updateChatName(chatId, name) {
    return request.patch("/chat/name", {
        chat_id: chatId,
        name: name
    });
}

export function generateAndUpdateChatName(chatId) {
    return request.patch("/chat/generate-and-update-name", {
        chat_id: chatId
    });
}

export function archiveChat(chatId) {
    return request.patch(`/chat/archive/${chatId}`)
}