package com.takeaway.service;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.takeaway.dto.order.*;
import com.takeaway.dto.order.OrderHistoryResponse.ItemSummary;
import com.takeaway.dto.order.OrderHistoryResponse.OrderSummary;
import com.takeaway.entity.Dish;
import com.takeaway.entity.OrderInfo;
import com.takeaway.entity.OrderItem;
import com.takeaway.enums.OrderStatus;
import com.takeaway.exception.BusinessException;
import com.takeaway.mapper.*;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.*;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@RequiredArgsConstructor
public class OrderService {
    private final UserMapper users;
    private final DishMapper dishes;
    private final OrderInfoMapper orders;
    private final OrderItemMapper items;

    @Transactional(readOnly = true)
    public List<OrderHistoryResponse> history(long userId) {
        List<OrderInfo> orderList = orders.selectList(
                Wrappers.<OrderInfo>lambdaQuery().eq(OrderInfo::getUserId, userId));
        if (orderList.isEmpty()) return List.of();

        // 一次查出所有明细，再按订单号分组，避免每个订单单独查一次。
        Map<Long, List<ItemSummary>> grouped = new HashMap<>();
        for (OrderItem item : items.findHistoryItems(userId)) {
            Long orderId = item.getOrderId();
            if (!grouped.containsKey(orderId)) {
                grouped.put(orderId, new ArrayList<>());
            }
            grouped.get(orderId).add(ItemSummary.from(item));
        }

        List<OrderHistoryResponse> result = new ArrayList<>();
        for (OrderInfo order : orderList) {
            List<ItemSummary> details = grouped.getOrDefault(order.getId(), List.of());
            result.add(new OrderHistoryResponse(OrderSummary.from(order), details));
        }
        return result;
    }

    public OrderInfo get(long userId, long id) {
        return orders.findOwned(userId, id);
    }

    public OrderItem item(long userId, long id) {
        return items.findOwned(userId, id);
    }

    public List<OrderItem> forOrder(long userId, long id) {
        return items.findByOrder(userId, id);
    }

    public OrderInfo cart(long userId, long merchantId) {
        return orders.selectOne(Wrappers.<OrderInfo>lambdaQuery()
                .eq(OrderInfo::getUserId, userId)
                .eq(OrderInfo::getMerchantId, merchantId)
                .eq(OrderInfo::getStatus, OrderStatus.CREATED)
                .last("limit 1"));
    }

    private OrderInfo createCart(long userId, long merchantId) {
        OrderInfo cart = new OrderInfo();
        cart.setUserId(userId);
        cart.setMerchantId(merchantId);
        cart.setStatus(OrderStatus.CREATED);
        cart.setPriceSum(BigDecimal.ZERO);
        cart.setCreateTime(Instant.now().getEpochSecond());
        orders.insert(cart);
        return cart;
    }

    @Transactional
    public List<OrderItem> addItem(long userId, ChangeItemRequest req) {
        users.lockById(userId);
        OrderInfo cart = cart(userId, req.merchantId());
        OrderItem item = cart == null ? null : items.findByDish(cart.getId(), req.dishId());
        if (item == null) {
            Dish dish = dishes.selectById(req.dishId());
            if (dish == null || !dish.getMerchantId().equals(req.merchantId())) {
                throw new BusinessException(422, "商家没有此菜品");
            }

            if (cart == null) cart = createCart(userId, req.merchantId());

            // 首次加入购物车时保存菜名和单价，后续加减都使用这个价格。
            item = new OrderItem();
            item.setOrderId(cart.getId());
            item.setDishId(dish.getId());
            item.setDishName(dish.getName());
            item.setDishPrice(dish.getPrice());
            item.setNumber(1);
            items.insert(item);
        } else {
            item.setNumber(item.getNumber() + 1);
            items.updateById(item);
        }

        cart.setPriceSum(cart.getPriceSum().add(item.getDishPrice()));
        orders.updateById(cart);
        return forOrder(userId, cart.getId());
    }

    @Transactional
    public List<OrderItem> subtractItem(long userId, ChangeItemRequest req) {
        users.lockById(userId);
        OrderInfo cart = cart(userId, req.merchantId());
        if (cart == null) return null;

        OrderItem item = items.findByDish(cart.getId(), req.dishId());
        if (item != null && item.getNumber() > 0) {
            item.setNumber(item.getNumber() - 1);
            items.updateById(item);
            cart.setPriceSum(cart.getPriceSum().subtract(item.getDishPrice()));
            orders.updateById(cart);
        }
        return forOrder(userId, cart.getId());
    }

    @Transactional
    public OrderInfo submit(long userId, long id) {
        users.lockById(userId);
        OrderInfo order = orders.findOwned(userId, id);
        if (order == null || order.getStatus() != OrderStatus.CREATED) return null;

        order.setStatus(OrderStatus.SUBMITTED);
        order.setSubmitTime(Instant.now().getEpochSecond());
        orders.updateById(order);
        return order;
    }

    @Transactional
    public OrderInfo cancel(long userId, long id) {
        users.lockById(userId);
        OrderInfo order = orders.findOwned(userId, id);
        if (order == null || order.getStatus() != OrderStatus.CREATED) return null;

        order.setStatus(OrderStatus.CANCELLED);
        orders.updateById(order);
        return order;
    }
}
