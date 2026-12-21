package com.takeaway.dto.chat;

import jakarta.validation.constraints.*;

public record CreateChatRequest(
        @NotNull @Size(max = 200) String name
) {}
