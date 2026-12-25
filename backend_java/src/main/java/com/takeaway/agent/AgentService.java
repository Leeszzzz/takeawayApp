package com.takeaway.agent;

import com.takeaway.dto.chat.*;
import com.takeaway.exception.BusinessException;
import com.takeaway.mapper.ChatMapper;
import com.takeaway.repository.MessageRepository;
import com.takeaway.service.DishService;
import com.takeaway.service.OrderService;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.messages.*;
import org.springframework.stereotype.Service;
import org.springframework.web.servlet.mvc.method.annotation.SseEmitter;
import reactor.core.scheduler.Schedulers;

@Service
@RequiredArgsConstructor
public class AgentService {
    private final ChatClient client;
    private final ChatMapper chats;
    private final MessageRepository history;
    private final DishService dishes;
    private final OrderService orders;

    public List<MessageResponse> messages(long userId, long chatId) {
        if (chats.findOwned(userId, chatId) == null) return null;
        return history.list(userId, chatId);
    }

    public String title(List<MessageResponse> events) {
        return client.prompt().messages(ChatContext.from(events))
                .user("根据以上对话生成8到14字的中文标题。只输出标题，不要前缀、格式标记、引号、结尾标点或换行。")
                .call().content();
    }

    public SseEmitter send(long userId, SendMessageRequest req) {
        var events = messages(userId, req.chatId());
        if (events == null) throw new BusinessException(404, "对话不存在");

        SseEmitter emitter = new SseEmitter();
        ChatStream stream = new ChatStream(emitter, req.msg());
        var messages = ChatContext.from(events);
        messages.add(new UserMessage(req.msg()));
        var dishTools = new DishTools(dishes, stream);
        var orderTools = new OrderTools(userId, orders, stream);

        var subscription = client.prompt()
                .system("你是外卖的个人助手，擅长使用工具解决问题，一般使用中文对话")
                .messages(messages)
                .tools(dishTools, orderTools)
                .stream().chatResponse()
                // SSE 写入和 SQLite 操作可能阻塞，避免占用模型的网络线程。
                .publishOn(Schedulers.boundedElastic())
                .doOnNext(response -> {
                    if (response.getResult() == null) return;
                    var message = response.getResult().getOutput();
                    for (var part : message.getReasoning()) {
                        stream.emit("reasoning_content", part.text());
                    }
                    stream.emit("content", message.getText());
                })
                // 前端在连接关闭后立即请求生成标题，先保存完整对话。
                .doOnComplete(() -> history.save(userId, req.chatId(), stream.finish()))
                .then()
                .subscribe(null, emitter::completeWithError, emitter::complete);

        stream.bind(subscription);
        return emitter;
    }
}
