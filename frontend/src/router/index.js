import {createRouter, createWebHistory} from 'vue-router'

import mainPage from "../pages/mainPage.vue"
import homePage from "../pages/home/homePage.vue"
import agentPage from "../pages/home/agentPage.vue";
import userPage from "../pages/home/userPage.vue"
import dishPage from "../pages/order/dishPage.vue";
import menuPage from "../pages/order/menuPage.vue"
import orderPage from "../pages/order/orderPage.vue"
import loginPage from "../pages/login/login.vue"
import registerPage from "../pages/login/register.vue"
import filteredDishPage from "../pages/order/filteredDishPage.vue";
import userInfoPage from "../pages/user/userInfoPage.vue";
import orderHistoryPage from "../pages/user/orderHistoryPage.vue";

const routes = [
    {path: "/", redirect: "/page"},
    {
        //主界面的三个子界面
        path: "/page", component: mainPage, name: "mainPage",
        redirect: "/page/home",
        children: [
            {path: "/page/home", component: homePage, name: "homePage"},
            {path: "/page/agent", component: agentPage, name: "agentPage"},
            {path: "/page/user", component: userPage, name: "userPage"},
        ]
    },
    {path: "/page/login", component: loginPage, name: "loginPage"},
    {path: "/page/register", component: registerPage, name: "registerPage"},
    {path: "/page/dish", component: dishPage, name: "dishPage"},
    {path: "/page/filteredDish", component: filteredDishPage, name: "filteredDishPage"},
    {path: "/page/menu", component: menuPage, name: "menuPage"},
    {path: "/page/order", component: orderPage, name: "orderPage"},
    {path: "/page/user/userInfo", component: userInfoPage, name: "userInfoPage"},
    {path: "/page/user/orderHistory", component: orderHistoryPage, name: "orderHistoryPage"},
]

export default createRouter(
    {
        history: createWebHistory(),
        routes
    }
)