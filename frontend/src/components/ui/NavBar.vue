<script setup>
import Button from "primevue/button"
import Popover from "primevue/popover"
import { useRouter } from "vue-router"
import { useUserStore } from "../../stores/userStore"
import { computed, ref } from "vue"

const op = ref()

const toggle = (event) => {
  op.value.toggle(event);
}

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
    <ul class="flex flex-row items-center gap-3">
      <template v-if="isAuthenticated">
        <li>
          <Button label="Vos listes"
            @click="navigateToYourLists"
            severity="primary"
            icon="pi pi-list-check" />
        </li>
        <li>
          <!-- profile picture -->
          <div>
            <img v-if="userStore.user?.picture"
              :src="userStore.user?.picture"
              alt="avatar"
              class="w-10 h-10 rounded-full object-cover cursor-pointer border border-gray-300"
              @click="toggle($event)" />
            <div v-else
              class="w-10 h-10 rounded-full bg-surface-200 flex items-center justify-center cursor-pointer border border-gray-300"
              @click="toggle($event)">
            </div>
          </div>
          <Popover ref="op">
            <div class="flex flex-col gap-2 w-[200px]">
              <div class="text-sm font-medium text-gray-700/50">{{ username }}</div>
              <Button label="Profil"
                @click="navigateToProfile"
                severity="secondary"
                icon="pi pi-user"
                size="small"
                class="justify-start" />
              <Button label="Déconnexion"
                @click="handleLogout"
                severity="danger"
                outlined
                icon="pi pi-sign-out"
                size="small"
                class="justify-start" />
            </div>
          </Popover>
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