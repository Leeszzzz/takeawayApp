import request from "./request.js";

export function getDishAll() {
    return request.get("/dish");
}

export function getDishById(dishId) {
    return request.get(`/dish/${dishId}`);
}

export function getDishByMerchantId(merchantId) {
    return request.get(`/dish/merchant/${merchantId}`);
}

export function searchDishByName(name) {
    return request.get("/dish/like", {
        params: {name}
    });
}

export function getDishByClassificationId(classification_id) {
    return request.get(`/dish/classification/${classification_id}`);
}