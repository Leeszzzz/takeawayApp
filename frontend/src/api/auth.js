import request from "./request.js";

export function login(phone, password) {
    return request.post("/auth/login", {
        phone: phone,
        password: password,
    })
}