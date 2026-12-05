import {createRouter, createWebHistory} from 'vue-router'

import userLayout from "../pages/user/userLayout.vue"
import userHomePage from "../pages/user/home/homePage.vue"
import userAgentPage from "../pages/user/home/agentPage.vue";
import userInfoPage from "../pages/user/home/infoPage.vue"
import userDishPage from "../pages/user/order/dishPage.vue";
import userMenuPage from "../pages/user/order/menuPage.vue"
import userOrderPage from "../pages/user/order/orderPage.vue"
import loginPage from "../pages/auth/login.vue"
import userRegisterPage from "../pages/user/register/register.vue"
import userFilteredDishPage from "../pages/user/order/filteredDishPage.vue";
import UserDetailPage from "../pages/user/userInfo/userDetailPage.vue";
import userOrderHistoryPage from "../pages/user/userInfo/orderHistoryPage.vue";
import roleLayout from "../pages/roleLayout.vue";
import merchantLayout from "../pages/merchant/merchantLayout.vue";
import riderLayout from "../pages/rider/riderLayout.vue";

const routes = [
    {path: "/login", component: loginPage, name: "loginPage"},
    {
        path: "/",
        component: roleLayout,
        name: "roleLayout",
        children: [
            {path: "", redirect: "user"},
            // 用户
            {
                path: "user",
                children: [
                    {
                        path: "", component: userLayout,
                        children: [
                            {path: "", redirect: "/user/home"},
                            {path: "home", component: userHomePage, name: "userHomePage"},
                            {path: "agent", component: userAgentPage, name: "userAgentPage"},
                            {path: "info", component: userInfoPage, name: "userInfoPage"},
                        ]
                    },
                    {path: "register", component: userRegisterPage, name: "userRegisterPage"},
                    {path: "dish", component: userDishPage, name: "userDishPage"},
                    {path: "filteredDish", component: userFilteredDishPage, name: "userFilteredDishPage"},
                    {path: "menu", component: userMenuPage, name: "userMenuPage"},
                    {path: "order", component: userOrderPage, name: "userOrderPage"},
                    {path: "detail", component: UserDetailPage, name: "userDetailPage"},
                    {path: "orderHistory", component: userOrderHistoryPage, name: "userOrderHistoryPage"},
                ]
            },
            // 商家
            {
                path: "merchant",
                children: [
                    {
                        path: "", component: merchantLayout,
                        children: [
                            {path: "", redirect: "/merchant/home"},
                        ]
                    }
                ]
            },
            // 骑手
            {
                path: "rider",
                children: [
                    {
                        path: "", component: riderLayout,
                        children: [
                            {path: "", redirect: "/rider/home"},
                        ]
                    }
                ]
            }
        ]
    },
]

export default createRouter(
    {
        history: createWebHistory(),
        routes
    }
)