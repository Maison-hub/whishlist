<script setup>
import WishList from "./components/WishList.vue";
import NavBar from "./components/NavBar.vue";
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
  <NavBar />
  <RouterView />
</template>

<style scoped>

</style>
