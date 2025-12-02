import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import PrimeVue from 'primevue/config'
import Button from "primevue/button"
import Aura from '@primeuix/themes/aura'
import {ColorPicker} from "primevue";

const app = createApp(App)
app.use(PrimeVue, {
    theme: {
        preset: Aura
    }
});
app.mount('#app')
app.component('Button', Button);
app.component('ColorPicker', ColorPicker);