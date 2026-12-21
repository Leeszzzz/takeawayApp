package com.takeaway.entity;

import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import com.takeaway.enums.OrderStatus;
import java.math.BigDecimal;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@TableName("order_info")
public class OrderInfo {
    @TableId
    private Long id;
    private OrderStatus status;
    private Long userId;
    private Long merchantId;
    private BigDecimal priceSum;
    private Long createTime;
    private Long submitTime;
    private Long riderId;
}
