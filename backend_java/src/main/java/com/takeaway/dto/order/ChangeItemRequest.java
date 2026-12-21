package com.takeaway.dto.order;

import jakarta.validation.constraints.*;

public record ChangeItemRequest(
        @NotNull Long merchantId,
        @NotNull Long dishId
) {}
