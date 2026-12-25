package com.takeaway.agent;

import com.takeaway.dto.chat.MessageResponse;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import org.springframework.web.servlet.mvc.method.annotation.SseEmitter;
import reactor.core.Disposable;
import reactor.core.Disposables;

final class ChatStream {
    private final SseEmitter emitter;
    private final Disposable.Swap subscription = Disposables.swap();
    private final List<MessageResponse> events = new ArrayList<>();
    private final StringBuilder text = new StringBuilder();
    private String current;

    ChatStream(SseEmitter emitter, String question) {
        this.emitter = emitter;
        emitter.onTimeout(subscription::dispose);
        emitter.onError(error -> subscription.dispose());
        emitter.onCompletion(subscription::dispose);
        events.add(new MessageResponse("human", question));
    }

    void bind(Disposable task) {
        subscription.update(task);
    }

    synchronized void emit(String type, String chunk) {
        if (subscription.isDisposed() || chunk == null || chunk.isEmpty()) return;
        if (!type.equals(current) || type.equals("tool_calls")) flushEvent();
        current = type;
        text.append(chunk);
        try {
            emitter.send(SseEmitter.event().name(type).data(chunk));
        } catch (IOException e) {
            // 客户端断开时容器会处理写入异常，这里只停止模型生成。
            subscription.dispose();
        }
    }

    private void flushEvent() {
        if (current != null) events.add(new MessageResponse(current, text.toString()));
        text.setLength(0);
    }

    synchronized List<MessageResponse> finish() {
        flushEvent();
        return List.copyOf(events);
    }
}
