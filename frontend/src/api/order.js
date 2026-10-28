import request from "./request.js";

export function getOrdersByUserId() {
    return request.get(`/order/user`);
}

export function getOrderById(orderId) {
    return request.get(`/order/${orderId}`);
}

export function getItemsByOrderId(orderId) {
    return request.get(`/order/${orderId}/item`);
}

export function getOrderByUserAndMerchant(merchantId) {
    return request.post("/order/order-by-user-merchant", {
        merchant_id: merchantId
    });
}

export function addOrderItem(merchantId, dishId) {
    return request.post("/order/item/add", {
        merchant_id: merchantId,
        dish_id: dishId
    });
}

export function subOrderItem(merchantId, dishId) {
    return request.post("/order/item/sub", {
        merchant_id: merchantId,
        dish_id: dishId
    });
}

export function submitOrder(orderId) {
    return request.post("/order/submit", {
        order_id: orderId
    });
}
