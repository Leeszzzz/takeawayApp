import request from "./request.js";

export function getOrdersByUserId(userId) {
    return request.get(`/order/user/${userId}`);
}

export function getOrderById(orderId) {
    return request.get(`/order/${orderId}`);
}

export function getItemsByOrderId(orderId) {
    return request.get(`/order/${orderId}/item`);
}

export function getOrderByUserAndMerchant(userId, merchantId) {
    return request.post("/order/order-by-user-merchant", {
        user_id: userId,
        merchant_id: merchantId
    });
}

export function addOrderItem(userId, merchantId, dishId) {
    return request.post("/order/item/add", {
        user_id: userId,
        merchant_id: merchantId,
        dish_id: dishId
    });
}

export function subOrderItem(userId, merchantId, dishId) {
    return request.post("/order/item/sub", {
        user_id: userId,
        merchant_id: merchantId,
        dish_id: dishId
    });
}

export function submitOrder(orderId) {
    return request.post("/order/submit", {
        order_id: orderId
    });
}
