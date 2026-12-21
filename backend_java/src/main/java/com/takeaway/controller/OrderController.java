package com.takeaway.controller;

import com.takeaway.dto.order.*;
import com.takeaway.entity.OrderInfo;
import com.takeaway.entity.OrderItem;
import com.takeaway.service.OrderService;
import jakarta.validation.Valid;

import java.util.List;

import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
@RequestMapping("/order")
public class OrderController {
    private final OrderService orders;

    @GetMapping("/user")
    public List<OrderHistoryResponse> history(@RequestAttribute long userId) {
        return orders.history(userId);
    }

    @GetMapping("/{id}/item")
    public List<OrderItem> items(@RequestAttribute long userId, @PathVariable long id) {
        return orders.forOrder(userId, id);
    }

    @GetMapping("/{id}")
    public OrderInfo get(@RequestAttribute long userId, @PathVariable long id) {
        return orders.get(userId, id);
    }

    @GetMapping("/item/byItem/{id}")
    public OrderItem item(@RequestAttribute long userId, @PathVariable long id) {
        return orders.item(userId, id);
    }

    @PostMapping("/order-by-user-merchant")
    public OrderInfo cart(@RequestAttribute long userId, @Valid @RequestBody CartRequest req) {
        return orders.cart(userId, req.merchantId());
    }

    @PostMapping("/item/add")
    public List<OrderItem> add(@RequestAttribute long userId, @Valid @RequestBody ChangeItemRequest req) {
        return orders.addItem(userId, req);
    }

    @PostMapping("/item/sub")
    public List<OrderItem> sub(@RequestAttribute long userId, @Valid @RequestBody ChangeItemRequest req) {
        return orders.subtractItem(userId, req);
    }

    @PostMapping("/submit")
    public OrderInfo submit(@RequestAttribute long userId, @Valid @RequestBody OrderRequest req) {
        return orders.submit(userId, req.orderId());
    }

    @PostMapping("/cancel")
    public OrderInfo cancel(@RequestAttribute long userId, @Valid @RequestBody OrderRequest req) {
        return orders.cancel(userId, req.orderId());
    }
}
