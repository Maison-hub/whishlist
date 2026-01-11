<script setup>
import Button from "primevue/button"
    
import {useRouter} from "vue-router";
const router = useRouter()
// const route = useRoute()
function navigateIndex(){
    router.push('/');
}

function navigateConnexionPage(){
    router.push('/login');
}

function navigateInscriptionPage(){
    router.push('/register');
}
</script>

<template>
  <nav class="p-4 bg-surface-700 flex justify-between items-center">
    <div class="font-bold cursor-pointer" @click="navigateIndex">Wishlist</div>
    <ul class="flex flex-row items-end gap-3">
        <li>
            <Button label="Login" @click="navigateConnexionPage" severity="secondary"/>
        </li>
        <li>
            <Button label="Register" @click="navigateInscriptionPage" severity="secondary"/>
        </li>
    </ul>
  </nav>
</template>