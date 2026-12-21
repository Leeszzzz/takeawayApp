package com.takeaway.dto.auth;

import jakarta.validation.constraints.*;

public record LoginRequest(
        @NotNull String phone,
        @NotNull String password
) {}
