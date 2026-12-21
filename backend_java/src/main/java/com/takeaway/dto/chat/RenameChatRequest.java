package com.takeaway.dto.chat;

import jakarta.validation.constraints.*;

public record RenameChatRequest(
        @NotNull Long chatId,
        @NotNull @Size(max = 200) String name
) {}
