<template>
  <div class="max-w-md mx-auto p-6 bg-white rounded-2xl shadow space-y-4">
    <h2 class="text-2xl font-bold text-center">Inscription</h2>
    <InputText v-model="username" placeholder="Nom d'utilisateur" class="w-full"/>
    <InputText v-model="email" placeholder="Email" class="w-full" />
    <Password v-model="password" placeholder="Mot de passe" :feedback="false" class="w-full" />
    <Password v-model="confirm" placeholder="Confirmer le mot de passe" :feedback="false" class="w-full" />
    <Button label="Créer un compte" class="w-full" @click="register"/>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import InputText from "primevue/inputtext"
import Password from "primevue/password"
import axios from 'axios'

const username = ref('')
const email = ref('')
const password = ref('')
const confirm = ref('')

const register = async () => {
  if (password.value !== confirm.value) {
    alert("Les mots de passe ne correspondent pas")
    return
  }

  try {
    const res = await axios.post("http://localhost:5001/auth/register", {
      username: username.value,
      email: email.value,
      password: password.value
    })

    console.log("Succèèèès :", res.data)

    // Stocker le token JWT
    localStorage.setItem("token", res.data.access_token)

    alert("Le compte est créé !!")
  } catch (err) {
    console.log("Erreur backend :", err.response?.data);
    alert(err.response?.data?.msg || "Erreur inconnue")
  }
}
</script>
