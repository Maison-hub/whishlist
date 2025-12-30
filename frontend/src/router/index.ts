import { createRouter, createWebHistory } from 'vue-router'
import ConnexionForm from "../components/auth/ConnexionForm.vue";
import InscriptionForm from "../components/auth/InscriptionForm.vue";
import WishList from "../components/wishlist/WishList.vue";
import LoginView from "../views/LoginView.vue";
import RegisterView from "../views/RegisterView.vue";
import WishlistView from "../views/WishlistView.vue";

const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: '/',
            name: 'home',
            redirect: '/wishlist',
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
            path: '/wishlist',
            name: 'wishlist',
            component: WishlistView,
            meta: { requiresAuth: true },
        },
    ]
})

export default router
