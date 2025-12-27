<script setup lang="ts">

import { ref } from 'vue'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'
import axios from 'axios'
import { useRouter } from 'vue-router'

const router = useRouter()
const username = ref('')
const password = ref('')

const connexion = async () => {
  try {
    const res = await axios.post("http://localhost:5001/auth/login", {
      username: username.value,
      password: password.value
    }, { withCredentials: true })
    
    console.log("Connecté !", res.data)

    alert("Vous êtes connecté avec succès !")

    router.push('/')
  } catch (err) {
    console.log("Erreur backend :", err.response?.data)
    alert(err.response?.data?.msg || "Erreur inconnue")
  }
}
</script>

<template>
    <div class="max-w-md mx-auto p-6 bg-white rounded-2xl shadow space-y-4">
      <h2 class="text-2xl font-bold text-center">Connexion</h2>
      <InputText v-model="username" placeholder="Nom d'utilisateur" class="w-full" />
      <Password v-model="password" placeholder="Mot de passe" :feedback="false" class="w-full" />
      <Button label="Se connecter" class="w-full" @click="connexion"/>
    </div>

</template>

<style scoped>

</style>