package com.takeaway.controller;

import com.takeaway.dto.chat.*;
import com.takeaway.entity.Chat;
import com.takeaway.service.ChatService;
import jakarta.validation.Valid;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
@RequestMapping("/chat")
public class ChatController {
    private final ChatService chats;

    @GetMapping
    public List<Chat> all(@RequestAttribute long userId) {
        return chats.all(userId);
    }

    @PostMapping("/create")
    public Chat create(@RequestAttribute long userId, @Valid @RequestBody CreateChatRequest req) {
        return chats.create(userId, req.name());
    }

    @PatchMapping("/name")
    public Chat rename(@RequestAttribute long userId, @Valid @RequestBody RenameChatRequest req) {
        return chats.rename(userId, req.chatId(), req.name());
    }

    @PatchMapping("/generate-and-update-name")
    public Object generateName(@RequestAttribute long userId, @Valid @RequestBody ChatRequest req) {
        return chats.generateName(userId, req.chatId());
    }

    @PatchMapping("/archive/{id}")
    public Chat archive(@RequestAttribute long userId, @PathVariable long id) {
        return chats.archive(userId, id);
    }
}
