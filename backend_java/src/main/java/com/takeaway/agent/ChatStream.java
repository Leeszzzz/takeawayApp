package com.takeaway.agent;

import com.takeaway.dto.chat.MessageResponse;
import java.io.*;
import java.util.ArrayList;
import java.util.List;
import static java.nio.charset.StandardCharsets.UTF_8;

final class ChatStream {
    private final OutputStream output;
    private final List<MessageResponse> events = new ArrayList<>();
    private final StringBuilder text = new StringBuilder();
    private String current;

    ChatStream(OutputStream output, String question) {
        this.output = output;
        events.add(new MessageResponse("human", question));
    }

    synchronized void emit(String type, String chunk) {
        if (chunk == null || chunk.isEmpty()) return;
        if (!type.equals(current) || type.equals("tool_calls")) flushEvent();
        current = type;
        text.append(chunk);
        String data = chunk.replace("\r\n", "\n").replace('\r', '\n').replace("\n", "\ndata: ");
        try {
            output.write(("event:" + type + "\ndata: " + data + "\n\n").getBytes(UTF_8));
            output.flush();
        } catch (IOException e) {
            throw new UncheckedIOException(e);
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
