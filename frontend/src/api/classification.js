import request from "./request.js";

export function getClassifications() {
    return request.get("/classification");
}
