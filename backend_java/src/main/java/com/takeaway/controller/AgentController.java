package com.takeaway.controller;

import com.takeaway.agent.AgentService;
import com.takeaway.dto.chat.*;
import jakarta.validation.Valid;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.method.annotation.StreamingResponseBody;

@RestController
@RequiredArgsConstructor
@RequestMapping("/agent")
public class AgentController {
    private final AgentService agent;

    @GetMapping("/messages/{id}")
    public List<MessageResponse> messages(@RequestAttribute long userId, @PathVariable long id) {
        return agent.messages(userId, id);
    }

    @PostMapping(value = "/chat", produces = "text/event-stream;charset=UTF-8")
    public StreamingResponseBody chat(@RequestAttribute long userId, @Valid @RequestBody SendMessageRequest req) {
        return agent.send(userId, req);
    }
}
