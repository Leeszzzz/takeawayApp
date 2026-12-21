package com.takeaway.dto.order;

import com.takeaway.entity.OrderInfo;
import com.takeaway.entity.OrderItem;
import java.math.BigDecimal;
import java.util.List;

// 历史订单只展示订单摘要和菜品明细。
public record OrderHistoryResponse(OrderSummary order, List<ItemSummary> items) {
    public record OrderSummary(long id, int status, long merchantId, BigDecimal priceSum,
                               Long createTime, Long submitTime) {
        public static OrderSummary from(OrderInfo order) {
            return new OrderSummary(order.getId(), order.getStatus().getCode(), order.getMerchantId(),
                    order.getPriceSum(), order.getCreateTime(), order.getSubmitTime());
        }
    }

    public record ItemSummary(long id, long dishId, String dishName, BigDecimal dishPrice, int number) {
        public static ItemSummary from(OrderItem item) {
            return new ItemSummary(item.getId(), item.getDishId(), item.getDishName(),
                    item.getDishPrice(), item.getNumber());
        }
    }
}
