import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import PrimeVue from 'primevue/config'
import Aura from '@primeuix/themes/aura'
import router from "./router";
import {ColorPicker, Dialog, Dropdown, Message, Toast, ToastService} from "primevue";
import Button from "primevue/button";
import { definePreset } from '@primeuix/themes';
import 'primeicons/primeicons.css';
import Checkbox from "primevue/checkbox";

const CustomPreset = definePreset(Aura, {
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

const app = createApp(App)
app.use(PrimeVue, {
    theme: {
        preset: CustomPreset
    }
});
app.use(router)
app.use(ToastService);
app.component('Checkbox', Checkbox)
app.component('Button', Button);
app.component('ColorPicker', ColorPicker);
app.component('Dialog',Dialog)
app.component('Dropdown',Dropdown)
app.component('Toast',Toast)
app.component('Message',Message)

app.mount('#app')