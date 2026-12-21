package com.takeaway.dto.user;

import jakarta.validation.constraints.*;

public record UpdateUserRequest(
        @NotNull @Size(max = 20) String name,
        @Size(max = 50) String address,
        @NotNull @Size(max = 20) String phone
) {}
