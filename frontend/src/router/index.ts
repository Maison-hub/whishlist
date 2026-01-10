import { createRouter, createWebHistory } from 'vue-router'
import LoginView from "../views/LoginView.vue";
import RegisterView from "../views/RegisterView.vue";
import WishlistView from "../views/WishlistView.vue";
import Index from "../views/Index.vue";
import YourListsView from "../views/YourLists.vue";

const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: '/',
            name: 'home',
            component: Index,
            // component: Wishlist,
        },
        {
            path: '/login',
            name: 'login',
            component:LoginView ,
        },
        {
            path: '/register',
            name: 'register',
            component: RegisterView,
        },
        {
            path: '/lists',
            name: 'lists',
            component: YourListsView,
            meta: { requiresAuth: true },
        },
        {
            path: '/lists/:listId',
            name: 'wishlist',
            component: WishlistView,
            meta: { requiresAuth: true },
        },
    ]
})

export default router
