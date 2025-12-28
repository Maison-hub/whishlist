<template>
  <div class="p-6 bg-white rounded-xl shadow-lg space-y-6">
  <h2 class="text-3xl font-semibold text-center text-blue-800">Créer un compte</h2>
    <div>
      <InputText v-model="email" placeholder="Email" class="w-full"/>
      <Message v-show="!email" severity="error" variant="simple" size="small" class="p-1.5">Email is required</Message>
    </div>
    <div>

      <Password v-model="password" placeholder="Mot de passe" :feedback="false" inputClass="w-full" class="w-full"/>
      <Message v-show="!password" severity="error" variant="simple" size="small" class="p-1.5">Password is required</Message>
    </div>
    <div>
      <Password v-model="confirm" placeholder="Confirmer le mot de passe" :feedback="false" inputClass="w-full" class="w-full"/>
      <Message v-show="!confirm" severity="error" variant="simple" size="small" class="p-1.5">Confirm Password is required</Message>
    </div>

    <Button
        label="S'inscrire"
        class="w-full bg-blue-800 text-white font-semibold py-3 rounded-lg hover:bg-blue-700 transition duration-300"
    />

    <div class="text-center text-sm text-gray-600">
      <p>Déjà un compte ?
        <router-link to="/login" class="text-blue-600 hover:underline">Se connecter</router-link>
      </p>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'

const email = ref('')
const password = ref('')
const confirm = ref('')
</script>

<style scoped>
</style>
