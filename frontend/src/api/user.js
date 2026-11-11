import request from "./request.js";

export function register(phone, password, name, address) {
    return request.post("/user/register", {
        phone: phone,
        password: password,
        name: name,
        address: address,
    })
}

export function login(phone, password) {
    return request.post("/user/login", {
        phone: phone,
        password: password,
    })
}

export function me() {
    return request.get("/user/me")
}

export function updateUserInfo(name, address, phone) {
    return request.patch("/user/update-info", {
        name: name,
        phone: phone,
        address: address
    })
}
export function uploadAvatar(formData) {
    return request.post("/user/upload-avatar", formData)
}