<script setup lang="ts">
import { ref } from 'vue'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'
import Message from 'primevue/message'
import { useRouter } from "vue-router"
import { useToast } from 'primevue/usetoast'
import { useUserStore } from '@/stores/userStore'


const router = useRouter()
const userStore = useUserStore()
const email = ref('')
const password = ref('')

const touchedEmail = ref(false)
const touchedPassword = ref(false)
const submitted = ref(false)
const toast = useToast()

const connexion = async () => {
  submitted.value = true

  // validation client simple : arrêter si manquant
  if (!email.value || !password.value) return

  try {
    const res = await userStore.login(email.value, password.value)
    await userStore.fetchCurrentUser()
    console.log("Connecté !", res)
    toast.add({ severity: 'success', summary: 'Succès', detail: "Vous êtes connecté avec succès !", life: 3000 })
    router.push('/lists')
  } catch (err) {
    console.log("Erreur backend :", err.response?.data)
    toast.add({ severity: 'error', summary: 'Erreur', detail: err.response?.data?.msg || "Erreur inconnue", life: 3000 })
  }
}
</script>

<template>
  <div class="p-6 bg-surface-50 rounded-2xl shadow-lg space-y-6">
    <h2 class="text-3xl font-semibold text-center text-primary-500">Connexion</h2>
    <form class="space-y-4" 
      @submit.prevent="connexion">
      <div>
        <InputText v-model="email"
 
        placeholder="Email"
        class="w-full"
          @blur="touchedEmail = true" />
        <Message v-show="(touchedEmail || submitted) && !email"
        severity="error"
        variant="simple"
        size="small"
          class="p-1.5">Email is required</Message>
      </div>
      <div>
        <Password v-model="password"
        placeholder="Mot de passe"
        :toggleMask="true"
        :feedback="false"
        class="w-full"
        inputClass="w-full"
        @blur="touchedPassword = true"
/>
        <Message v-show="(touchedPassword || submitted) && !password"

        severity="error"
        variant="simple"
        size="small"
        class="p-1.5">Password is required</Message>
      </div>
      <div>
        <Button label="Se connecter"
        type="submit"
        class="w-full"
        @click="connexion" />
      </div>
      <div class="text-center text-sm text-gray-600">
        <p>Pas encore de compte ?
          <router-link to="/register"
            class="text-blue-600 hover:underline">S'inscrire</router-link>
        </p>
      </div>
    </form>
  </div>
</template>

<style scoped>
</style>