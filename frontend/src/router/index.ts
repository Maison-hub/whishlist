import { createRouter, createWebHistory } from 'vue-router'
import ConnexionForm from "../components/ConnexionForm.vue";
import InscriptionForm from "../components/InscriptionForm.vue";
import WishList from "../components/WishList.vue";
import Index from "../pages/Index.vue";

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
            component:ConnexionForm ,
        },
        {
            path: '/register',
            name: 'register',
            component: InscriptionForm,
        },
        {
            path: '/wishlist',
            name: 'wishlist',
            component: Index,
            meta: { requiresAuth: true },
        },
    ]
})

export default router
