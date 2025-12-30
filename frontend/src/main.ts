import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import PrimeVue from 'primevue/config'
import Aura from '@primeuix/themes/aura'
import router from "./router";
import {ColorPicker} from "primevue";
import Button from "primevue/button";
import { definePreset } from '@primeuix/themes';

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
app.component('Button', Button);
app.component('ColorPicker', ColorPicker);
app.mount('#app')