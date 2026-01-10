<script setup>
import Button from "primevue/button"
import { useRouter } from "vue-router"
import { useUserStore } from "../../stores/userStore"
import { computed } from "vue"

const router = useRouter()
const userStore = useUserStore()

const username = computed(() => userStore.user?.username)
const isAuthenticated = computed(() => userStore.isAuthenticated)

function navigateIndex(){
    router.push('/')
}

function navigateConnexionPage(){
    router.push('/login')
}

function navigateInscriptionPage(){
    router.push('/register')
}

function navigateToProfile(){
    router.push('/profile')
}

function navigateToYourLists(){
    router.push('/lists')
}

async function handleLogout(){
    await userStore.logout()
    router.push('/login')
}
</script>

<template>
  <nav class="p-4 flex justify-between items-center bg-white shadow-sm">
    <div class="cursor-pointer text-primary-500 font-black" @click="navigateIndex">Wishlist</div>
    <ul class="flex flex-row items-end gap-3">
      <template v-if="isAuthenticated">
        <li class="text-gray-700 font-medium">
          <!-- Bienvenue, {{ username }}! -->
            <Button :label="username" @click="navigateToProfile" severity="secondary"/>
        </li>
        <li>
          <Button label="Déconnexion" @click="handleLogout" severity="secondary" variant="outlined"/>
        </li>
        <li>
          <Button label="Vos listes" @click="navigateToYourLists" severity="secondary" variant="outlined"/>
        </li>
      </template>
      <template v-else>
        <li>
          <Button label="Connexion" @click="navigateConnexionPage" severity="secondary"/>
        </li>
        <li>
          <Button label="S'inscrire" @click="navigateInscriptionPage" severity="secondary" variant="outlined"/>
        </li>
      </template>
    </ul>
  </nav>
</template>