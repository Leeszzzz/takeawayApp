package com.takeaway.enums;

import com.baomidou.mybatisplus.annotation.EnumValue;
import com.fasterxml.jackson.annotation.JsonValue;
import lombok.Getter;
import lombok.RequiredArgsConstructor;

@Getter
@RequiredArgsConstructor
public enum OrderStatus {
    CANCELLED(0),
    CREATED(1),
    SUBMITTED(2);

    @JsonValue
    @EnumValue
    private final int code;
}
