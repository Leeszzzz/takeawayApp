package com.takeaway.service;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.takeaway.agent.AgentService;
import com.takeaway.entity.Chat;
import com.takeaway.mapper.ChatMapper;
import java.util.List;
import java.util.Map;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
public class ChatService {
    private final ChatMapper chats;
    private final AgentService agent;

    public List<Chat> all(long userId) {
        var query = Wrappers.<Chat>lambdaQuery().eq(Chat::getUserId, userId).eq(Chat::getArchived, 0);
        return chats.selectList(query);
    }

    public Chat create(long userId, String name) {
        Chat chat = new Chat();
        chat.setUserId(userId);
        chat.setName(name);
        chat.setArchived(0);
        chat.setCount(0);
        chats.insert(chat);
        return chat;
    }

    public Chat rename(long userId, long id, String name) {
        chats.rename(userId, id, name);
        return chats.findOwned(userId, id);
    }

    public Object generateName(long userId, long id) {
        var messages = agent.messages(userId, id);
        if (messages == null) return null;
        if (messages.isEmpty()) return Map.of("error", "未找到对话资源");
        return rename(userId, id, agent.title(messages));
    }

    public Chat archive(long userId, long id) {
        chats.archive(userId, id);
        return chats.findOwned(userId, id);
    }
}
