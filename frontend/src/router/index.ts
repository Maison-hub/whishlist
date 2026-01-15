import { createRouter, createWebHistory } from 'vue-router'
import LoginView from "../views/LoginView.vue";
import RegisterView from "../views/RegisterView.vue";
import WishlistView from "../views/WishlistView.vue";
import Index from "../views/Index.vue";
import YourListsView from "../views/YourLists.vue";
import ProfileView from "../views/Profile.vue";
import { useUserStore } from "@/stores/userStore"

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
        {
            path: '/profile',
            name: 'profile',
            component: ProfileView,
            meta: { requiresAuth: true },
        }
    ]
})

// Navigation guard
router.beforeEach(async (to, from, next) => {
    const userStore = useUserStore();

    // Initialiser le store si pas encore fait
    if (!userStore.initialized) {
        await userStore.initializeAuth();
    }

    const isAuthenticated = userStore.isAuthenticated;
    // console.log("Navigation guard: ", to.fullPath, " | Authenticated: ", isAuthenticated, "| User:", userStore.user);

    // Si la route nécessite une authentification
    if (to.meta.requiresAuth && !isAuthenticated) {
        // Rediriger vers login
        next('/login');
    } else {
        next();
    }
});

export default router
