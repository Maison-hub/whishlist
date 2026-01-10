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
const username = ref('')
const password = ref('')

const touchedUsername = ref(false)
const touchedPassword = ref(false)
const submitted = ref(false)
const toast = useToast()

const connexion = async () => {
  submitted.value = true

  // validation client simple : arrêter si manquant
  if (!username.value || !password.value) return

  try {
    const res = await userStore.login(username.value, password.value)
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
    <div>
      <InputText v-model="username"
        placeholder="Email"
        class="w-full"
        @blur="touchedUsername = true"
/>
      <Message v-show="(touchedUsername || submitted) && !username"
        severity="error"
        variant="simple"
        size="small"
        class="p-1.5">Username is required</Message>
    </div>
    <div>
      <Password v-model="password"
        placeholder="Mot de passe"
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
      <Button
          label="Se connecter"
          class="w-full bg-blue-800 text-white font-semibold py-3 rounded-lg hover:bg-blue-700 transition duration-300"
          @click="connexion"
      />
    </div>
    <div class="text-center text-sm text-gray-600">
      <p>Pas encore de compte ?
        <router-link to="/register" class="text-blue-600 hover:underline">S'inscrire</router-link>
      </p>
    </div>
  </div>
</template>

<style scoped>
</style>