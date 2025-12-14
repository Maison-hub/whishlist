<script setup>
import WishList from "./components/WishList.vue";
import {useRouter} from "vue-router";
import {useRoute} from "vue-router";

const router = useRouter()
const route = useRoute()

function navigateConnexionPage(){
  router.push('/login');
}

function navigateInscriptionPage(){
  router.push('/register');
}
</script>

<template>
  <Button @click="navigateConnexionPage">Connexion</Button>
  <Button @click="navigateInscriptionPage">Inscription</Button>
  <RouterView />
</template>

<style scoped>

</style>
