package com.takeaway.dto.order;

import jakarta.validation.constraints.*;

public record OrderRequest(
        @NotNull Long orderId
) {}
