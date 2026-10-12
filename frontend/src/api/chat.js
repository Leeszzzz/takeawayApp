import request from "./request.js";

export function getChatsByUserId(userId) {
    return request.get("/chat", {
        params: {user_id: userId}
    });
}

export function createChat(userId, name) {
    return request.post("/chat/create", {
        user_id: userId,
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
