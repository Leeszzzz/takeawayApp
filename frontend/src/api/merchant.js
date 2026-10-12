import request from "./request.js";

export function getMerchantAll() {
    return request.get("/merchant");
}

export function getMerchantById(merchantId) {
    return request.get(`/merchant/${merchantId}`);
}
