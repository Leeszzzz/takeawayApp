import {createRouter, createWebHistory} from 'vue-router'

import mainPage from "../src/pages/mainPage.vue"
import homePage from "../src/pages/home/homePage.vue"
import AgentPage from "../src/pages/home/agentPage.vue"
import userPage from "../src/pages/home/userPage.vue"
import dishPage from "../src/pages/dish/dishPage.vue";
import agentPage from "../src/pages/home/agentPage.vue";

const routes = [
    {path: "/", redirect: "/page"},
    {
        //主界面的三个子界面
        path: "/page", component: mainPage, name: "mainPage",
        redirect: "/page/home",
        children: [
            {path: "/page/home", component: homePage, name: "homePage"},
            {path: "/page/agent", component: AgentPage, name: "agentPage"},
            {path: "/page/user", component: userPage, name: "userPage"},
        ]
    },
    {path: "/page/dish-info", component: dishPage, name: "dishPage"},
]

export default createRouter(
    {
        history: createWebHistory(),
        routes
    }
)