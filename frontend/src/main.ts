import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import PrimeVue from 'primevue/config'
import Aura from '@primeuix/themes/aura'
import router from "./router";
import { createPinia } from 'pinia'
import { ColorPicker, Dialog, Dropdown, Message, Toast, InputGroup, Textarea, Popover, ConfirmDialog } from "primevue";
import Button from "primevue/button";
import 'primeicons/primeicons.css';
import Checkbox from "primevue/checkbox";
import { definePreset } from '@primeuix/themes';
import ToastService from 'primevue/toastservice';
import ConfirmationService from 'primevue/confirmationservice';
import { useUserStore } from './stores/userStore'


const MyPreset = definePreset(Aura, {
    semantic: {
        primary: {
            50: '{orange.50}',
            100: '{orange.100}',
            200: '{orange.200}',
            300: '{orange.300}',
            400: '{orange.400}',
            500: '{orange.500}',
            600: '{orange.600}',
            700: '{orange.700}',
            800: '{orange.800}',
            900: '{orange.900}',
            950: '{orange.950}'
        }
    }
});

const pinia = createPinia()
const app = createApp(App)
app.use(pinia)
app.use(PrimeVue, {
    theme: {
        preset: MyPreset,
        options: {
            darkModeSelector: false,
        },
    }
});

app.use(router)
app.use(ToastService);
app.use(ConfirmationService);
// Hydrate l'utilisateur au chargement (token en cookie ou localStorage)
// const userStore = useUserStore(pinia)
// userStore.fetchCurrentUser().catch(() => { })
app.mount('#app')
app.component('Checkbox', Checkbox)
app.component('Button', Button);
app.component('ColorPicker', ColorPicker);
app.component('Dialog',Dialog)
app.component('Dropdown',Dropdown)
app.component('Toast',Toast)
app.component('Message',Message)
app.component('InputGroup', InputGroup)
app.component('Textarea', Textarea)
app.component('Popover', Popover)
app.component('ConfirmDialog', ConfirmDialog);
