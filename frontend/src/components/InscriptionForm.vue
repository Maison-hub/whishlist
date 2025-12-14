<template>
  <div class="max-w-md mx-auto p-6 bg-white rounded-2xl shadow space-y-4">
    <h2 class="text-2xl font-bold text-center">Inscription</h2>
    <InputText v-model="email" placeholder="Email" class="w-full" />
    <Password v-model="password" placeholder="Mot de passe" :feedback="false" class="w-full" />
    <Password v-model="confirm" placeholder="Confirmer le mot de passe" :feedback="false" class="w-full" />
    <Button label="Créer un compte" class="w-full"/>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'

const email = ref('')
const password = ref('')
const confirm = ref('')
</script>
