import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import PrimeVue from 'primevue/config'
import Aura from '@primeuix/themes/aura'
import router from "./router";
import {ColorPicker} from "primevue";
import Button from "primevue/button";

const app = createApp(App)
app.use(PrimeVue, {
    theme: {
        preset: Aura
    }
});
app.use(router)
app.mount('#app')
app.component('Button', Button);
app.component('ColorPicker', ColorPicker);