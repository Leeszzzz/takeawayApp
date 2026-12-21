package com.takeaway.dto.chat;

import jakarta.validation.constraints.*;

public record SendMessageRequest(
        @NotNull String msg,
        @NotNull Long chatId
) {}
