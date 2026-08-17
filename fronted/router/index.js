import {createRouter, createWebHistory} from 'vue-router'

import mainPage from "../src/pages/mainPage.vue"
import homePage from "../src/pages/home/homePage.vue"
import AgentPage from "../src/pages/home/agentPage.vue"
import userPage from "../src/pages/home/userPage.vue"

const routes = [
    {path: "/", redirect: "/main"},
    {
        //主界面的三个子界面
        path: "/main", component: mainPage,
        redirect: "/main/home",
        children: [
            {path: "/main/home", component: homePage},
            {path: "/main/groupShop", component: AgentPage},
            {path: "/main/user", component: userPage},
        ]
    },
]

export default createRouter(
    {
        history: createWebHistory(),
        routes
    }
)