import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import PrimeVue from 'primevue/config'
import Aura from '@primeuix/themes/aura'
import router from "./router";
import {ColorPicker, Dialog, Dropdown, Message, Toast, ToastService} from "primevue";
import Button from "primevue/button";
import 'primeicons/primeicons.css';
import Checkbox from "primevue/checkbox";

const app = createApp(App)
app.use(PrimeVue, {
    theme: {
        preset: Aura
    }
});
app.use(router)
app.use(ToastService);
app.mount('#app')
app.component('Checkbox', Checkbox)
app.component('Button', Button);
app.component('ColorPicker', ColorPicker);
app.component('Dialog',Dialog)
app.component('Dropdown',Dropdown)
app.component('Toast',Toast)
app.component('Message',Message)
