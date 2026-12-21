package com.takeaway.dto.order;

import jakarta.validation.constraints.*;

public record CartRequest(
        @NotNull Long merchantId
) {}
