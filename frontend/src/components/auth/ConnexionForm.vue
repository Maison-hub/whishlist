<script setup lang="ts">

import { ref } from 'vue'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'
import axios from "axios";
import {useRouter} from "vue-router";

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
  <div class="p-6 bg-white rounded-xl shadow-lg space-y-6">
  <h2 class="text-3xl font-semibold text-center text-blue-800">Connexion</h2>
    <div>
        <InputText
            v-model="username"
            placeholder="Email"
            class="w-full"
        />
      <Message v-show="!username" severity="error" variant="simple" size="small" class="p-1.5">Username is required</Message>
    </div>
    <div>

        <Password
            v-model="password"
            placeholder="Mot de passe"
            :feedback="false"
            class="w-full"
            inputClass="w-full"
        />
      <Message v-show="!password" severity="error" variant="simple" size="small" class="p-1.5">Password is required</Message>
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