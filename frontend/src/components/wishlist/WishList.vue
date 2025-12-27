<template>
  <div class="max-w-2xl mx-auto p-6 space-y-6">
    <h1 class="text-4xl font-bold text-center mb-6">
      🎄 Wishlist 🎁
    </h1>

    <div class="flex gap-2">
      <InputText v-model="newItem" placeholder="Ajouter un wish..." class="flex-1" />
      <Button
          icon="pi pi-plus"
          label="Ajouter"
          class="bg-blue-800"
          @click="addItem"
      />
    </div>
    <div v-if="wishes.length === 0" class="text-center text-gray-400 mt-10 space-y-2">
      <div class="text-5xl">🎁</div>
      <p class="text-lg">Aucun souhait pour l’instant</p>
      <p class="text-sm">Ajoute ton premier cadeau ✨</p>
    </div>
    <div v-else class="space-y-3">
      <WishCard
          v-for="(wish, index) in wishes"
          :key="index"
          :wish="wish"
          @toggle="wish.done = !wish.done"
          @remove="wishes.splice(index, 1)"/>

    </div>
  </div>

</template>

<script lang="ts" setup>
import { ref } from "vue"
import InputText from "primevue/inputtext"
import Button from "primevue/button"
import { Wish } from "../../types/wish.ts"
import WishCard from "./WishCard.vue";
const newItem = ref<string>("")
const wishes = ref<Wish[]>([])

const addItem = () => {
  if (!newItem.value.trim()) return
  wishes.value.push({ text: newItem.value, done: false })
}

const removeItem = (index) => {
  wishes.value.splice(index, 1)
}
</script>
