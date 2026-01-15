<script setup>
import {useRouter} from "vue-router";
import axios from "axios";
import { Toast, ConfirmDialog } from "primevue";

const router = useRouter()

async function logout() {
  try {
    const me = await axios.get(
      "http://localhost:5001/auth/me",
      { withCredentials: true }
    )

    // Si connecté → déconnexion
    await axios.post(
      "http://localhost:5001/auth/logout",
      {},
      { withCredentials: true }
    )

    alert("Vous êtes déconnecté !")
    router.push("/login")

  } catch (err) {
    // Si /auth/me renvoie 401 → la personne est déjà déconnectée
    if (err.response?.status === 401) {
      alert("Vous êtes déjà déconnecté.")
      router.push("/login")
      return
    }

    console.log("Erreur backend :", err.response?.data)
    alert(err.response?.data?.msg || "Erreur inconnue")
  }
}

</script>

<template>
  <!-- <Button @click="logout">Déconnexion</Button> -->
  <Toast />
  <ConfirmDialog></ConfirmDialog>
  <RouterView />
</template>

<style scoped>

</style>
