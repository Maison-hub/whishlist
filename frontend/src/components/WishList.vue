<template>
  <div class="max-w-2xl mx-auto p-6 space-y-6">
    <h1 class="text-4xl font-bold text-center mb-6">
      🎄 Wishlist 🎁
    </h1>

    <div class="gap-3">
      <InputText
          v-model="newItem"
          placeholder="Add a wish..."
          class="w-full"
      />
      <Button label="Add" @click="addItem" />
    </div>
    <div v-if="wishes.length === 0" class="text-center text-gray-400 mt-6">
      Pas encore de wish
      <div class="mt-2">Ajoute des KDO</div>
    </div>
    <WishCard :wish="wish" v-else v-for="wish in wishes"/>
  </div>
</template>

<script lang="ts" setup>
import { ref } from "vue"
import InputText from "primevue/inputtext"
import Button from "primevue/button"
import { Wish } from "../types/types"
import WishCard from "./WishCard.vue";
const newItem = ref<Partial<Wish>>("")
const wishes = ref<Wish[]>([])

const addItem = () => {
  if (!newItem.value.trim()) return
  wishes.value.push({ text: newItem.value, done: false })
  newItem.value = ""
}

const removeItem = (index) => {
  wishes.value.splice(index, 1)
}
</script>
