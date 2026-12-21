package com.takeaway.agent;

import com.takeaway.dto.order.OrderHistoryResponse;
import com.takeaway.service.OrderService;
import java.util.List;
import org.springframework.ai.tool.annotation.Tool;

public record OrderTools(long userId, OrderService orders, ChatStream stream) {
    @Tool(name = "query_order_by_user_id", description = "查询此用户所有订单")
    public List<OrderHistoryResponse> queryOrders() {
        stream.emit("tool_calls", "query_order_by_user_id");
        return orders.history(userId);
    }

    @Tool(name = "query_items_by_order_id", description = "根据订单号查询订单物品")
    public Object queryItems(long order_id) {
        stream.emit("tool_calls", "query_items_by_order_id");
        if (orders.get(userId, order_id) == null) return "订单不存在或无权访问";
        return orders.forOrder(userId, order_id);
    }
}
