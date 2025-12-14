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

    <ul v-else class="space-y-3">
      <li
          v-for="(wish, index) in wishes"
          :key="index"
          class="p-4 rounded-xl shadow bg-white flex justify-between items-center"
      >
        <div class="flex items-center gap-4">
          <Checkbox v-model="wish.done" binary />
          <span
              :class="[
              wish.done
                ? 'line-through opacity-50'
                : 'font-medium text-gray-800'
            ]"
          >
            {{ wish.text }}
          </span>
        </div>

        <Button
            icon="pi pi-trash"
            severity="danger"
            rounded
            text
            @click="removeItem(index)"
        />
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref } from "vue"
import InputText from "primevue/inputtext"
import Button from "primevue/button"
import Checkbox from "primevue/checkbox"

const newItem = ref("")
const wishes = ref([])

const addItem = () => {
  if (!newItem.value.trim()) return
  wishes.value.push({ text: newItem.value, done: false })
  newItem.value = ""
}

const removeItem = (index) => {
  wishes.value.splice(index, 1)
}
</script>
