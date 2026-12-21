package com.takeaway.dto.chat;

import jakarta.validation.constraints.*;

public record ChatRequest(
        @NotNull Long chatId
) {}
