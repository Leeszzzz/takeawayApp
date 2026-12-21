package com.takeaway.agent;

import com.takeaway.dto.chat.MessageResponse;
import java.util.ArrayList;
import java.util.List;
import org.springframework.ai.chat.messages.*;

final class ChatContext {
    // 工具名称和推理事件只用于页面展示，不作为下一轮的助手回答。
    static List<Message> from(List<MessageResponse> events) {
        List<Message> messages = new ArrayList<>();
        for (MessageResponse event : events) {
            switch (event.type()) {
                case "human" -> messages.add(new UserMessage(event.content()));
                case "content" -> messages.add(new AssistantMessage(event.content()));
            }
        }
        return messages;
    }
}
