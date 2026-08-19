import {createRouter, createWebHistory} from 'vue-router'

import mainPage from "../src/pages/mainPage.vue"
import homePage from "../src/pages/home/homePage.vue"
import agentPage from "../src/pages/home/agentPage.vue";
import userPage from "../src/pages/home/userPage.vue"
import dishPage from "../src/pages/order/dishPage.vue";
import menuPage from "../src/pages/order/menuPage.vue"
import orderPage from "../src/pages/order/orderPage.vue"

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
    {path: "/page/order", component: dishPage, name: "dishPage"},
    {path: "/page/menu", component: menuPage, name: "menuPage"},
    {path: "/page/order", component: orderPage, name: "orderPage"},
]

export default createRouter(
    {
        history: createWebHistory(),
        routes
    }
)