package com.takeaway.dto.user;

import jakarta.validation.constraints.*;

public record RegisterRequest(
        @NotNull @Pattern(regexp = "^1[3-9][0-9]{9}$") String phone,
        @NotNull @Size(min = 8, max = 16) String password,
        @Size(max = 20) String name,
        @Size(max = 50) String address
) {}
