import request from "./request.js";
import {fetchEventSource} from "@microsoft/fetch-event-source";

export function getMessagesByChatId(chatId) {
    return request.get(`/agent/messages/${chatId}`);
}

export function streamChat(body, token, handlers = {}) {
    return fetchEventSource("/api/agent/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify(body),
        ...handlers
    });
}
