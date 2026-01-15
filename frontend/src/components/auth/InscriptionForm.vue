<script lang="ts" setup>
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
const toast = useToast()
const email = ref('')
const username = ref('')
const password = ref('')
const confirm = ref('')

const touchedEmail = ref(false)
const touchedUsername = ref(false)
const touchedPassword = ref(false)
const touchedConfirm = ref(false)
const submitted = ref(false)

const register = async () => {
  submitted.value = true

  // validation client simple
  if (!email.value || !password.value || !confirm.value) return
  if (password.value !== confirm.value) return

  try {
    const res = await userStore.register(username.value, email.value, password.value)
    console.log("Succès :", res)
    toast.add({ severity: 'success', summary: 'Succès', detail: "Votre compte est créé !", life: 3000 })
    router.push('/login')
  } catch (err) {
    console.log("Erreur backend :", err.response?.data)
    toast.add({ severity: 'error', summary: 'Erreur', detail: err.response?.data?.msg || "Erreur inconnue", life: 3000 })
  }
}
</script>

<template>
  <div class="p-6 bg-white rounded-xl shadow-lg space-y-6">
    <h2 class="text-3xl font-semibold text-center text-primary-500">Créer un compte</h2>

    <div>
      <label for="username" class="block mb-2 font-medium text-gray-700">Nom d'utilisateur</label>
      <InputText v-model="username"
        placeholder="Nom d'utilisateur"
        class="w-full"
        @blur="touchedUsername = true" />
      <Message v-show="(touchedUsername || submitted) && !username"
        severity="error"
        variant="simple"
        size="small"
        class="p-1.5">
        Username is required
      </Message>
    </div>

    <div>
      <label for="email" class="block mb-2 font-medium text-gray-700">Email</label>
      <InputText v-model="email"
        placeholder="Email"
        class="w-full"
        @blur="touchedEmail = true" />
      <Message v-show="(touchedEmail || submitted) && !email"
        severity="error"
        variant="simple"
        size="small"
        class="p-1.5">
        Email is required
      </Message>
    </div>

    <div>
      <label for="password" class="block mb-2 font-medium text-gray-700">Mot de passe</label>
      <Password v-model="password"
        placeholder="Mot de passe"
        :feedback="true"
        toggleMask
        inputClass="w-full"
        class="w-full"
        @blur="touchedPassword = true" />
      <Message v-show="(touchedPassword || submitted) && !password"
        severity="error"
        variant="simple"
        size="small"
        class="p-1.5">
        Password is required
      </Message>
    </div>

    <div>
      <label for="confirm" class="block mb-2 font-medium text-gray-700">Confirmer le mot de passe</label>
      <Password v-model="confirm"
        placeholder="Confirmer le mot de passe"
        :feedback="false"
        toggleMask
        inputClass="w-full"
        class="w-full"
        @blur="touchedConfirm = true" />
      <Message v-show="(touchedConfirm || submitted) && !confirm"
        severity="error"
        variant="simple"
        size="small"
        class="p-1.5">
        Confirm Password is required
      </Message>
      <Message v-show="(touchedConfirm || submitted) && confirm && (confirm !== password)"
        severity="error"
        variant="simple"
        size="small"
        class="p-1.5">
        Les mots de passe ne correspondent pas
      </Message>
    </div>

    <Button
        label="S'inscrire"
      class="w-full py-3 rounded-lg  transition duration-300"
        @click="register"
    />

    <div class="text-center text-sm text-gray-600">
      <p>Déjà un compte ?
        <router-link to="/login" class="text-blue-600 hover:underline">Se connecter</router-link>
      </p>
    </div>
  </div>
</template>

<style scoped>
</style>