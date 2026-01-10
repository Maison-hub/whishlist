<script setup lang="ts">
import { Item } from "@/types/item.ts";
import {Wish} from "../../types/wish.ts";

interface Props{
  item: Item
  isOwner: boolean
}
const props = defineProps<Props>()

const emits = defineEmits<{
  (e: 'toggle'): void
  (e: 'remove'): void
  (e: 'edit', item: Item): void
}>()
</script>

<template>
  <div
    :class="`flex justify-between items-start p-4 bg-white rounded-lg shadow-sm hover:shadow-md transition ${props.item.isDone ? 'opacity-50' : ''}`">
    <div class=" flex flex-row items-center gap-4 relative">
      <div v-if="props.item.picture">
        <img :src="props.item.picture"
          alt="Image du wish"
          class="w-32 h-32 object-cover rounded mb-2" />
      </div>
      <div class="flex flex-col gap-2 items-start">
        <div class="flex flex-row items-baseline gap-2">
          <span :class="` font-bold text-2xl ${props.item.isDone ? 'line-through' : ''}`">
            {{ props.item.name }}
          </span>
          <span v-if="props.item.price"
            class="font-light italic opacity-60 text-sm">
            {{ props.item.price }} €
          </span>
        </div>
        <p class="opacity-60">
          {{ props.item.description }}
        </p>
      </div>
    </div>
    <div v-if="props.isOwner"
      class="flex flex-row items-start gap-2">
      <Button icon="pi pi-pencil"
        severity="secondary"
        @click="emits('edit', props.item)"></Button>
      <Button
        icon="pi pi-trash"
        severity="danger"
        variant="outlined"
        @click="emits('remove')">
      </Button>
    </div>
    <div v-else
      class="ml-4">
      <Button label="je prend ça"
        :disabled="props.item.isDone"
        @click="emits('toggle')"
        variant="outlined" />
    </div>
    <!-- <Checkbox :modelValue="false"
                @update:modelValue="emits('toggle')"
                binary /> -->
  </div>

</template>

<style scoped>

</style>