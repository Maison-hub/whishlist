<script setup lang="ts">
import { Item } from "@/types/item.ts";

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
  <div>
    <div
      :class="`flex justify-between items-center p-4 bg-white rounded-lg shadow-sm transition ${props.item.isDone ? '' : 'hover:shadow-md'}`">
      <div class=" flex flex-row items-center gap-4 relative opacity-50">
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
        <Button icon="pi pi-trash"
          severity="danger"
          variant="outlined"
          @click="emits('remove')">
        </Button>
      </div>
      <div v-else
        class="ml-4 flex flex-row items-center gap-2 opacity-100">

        <Checkbox v-if="props.item.isDone"
          :key="props.item.id"
          :modelValue="true"
          :readonly="true"
          size="large"
          binary />

        <Button v-else
          label="je prend ça"
          @click="emits('toggle')"
          variant="outlined" />
      </div>

    </div>
    <div v-if="!props.isOwner">
      <div v-if="props.item.isDone">
        <div class="flex flex-col gap-2 items-end mr-4 pt-2">
          <div class="flex flex-row items-center justify-start gap-2">
            <p>Pris par</p>
            <span class="font-bold">
              {{ props.item.doneUser?.username }}
            </span>
            <div class="rounded-full bg-gray-300 w-8 h-8">
              <img :src="props.item.doneUser?.picture"
                alt="avatar"
                class="w-8 h-8 rounded-full object-cover" />
            </div>
          </div>
          <div v-if="props.item.doneDescription"
            class="py-2 px-3 mr-4 rounded-b-lg rounded-tl-lg bg-white flex flex-col gap-1 shadow-md">
            <p class="text-xs opacity-50">Commentaire de {{ props.item.doneUser?.username }}</p>
            <p>{{ props.item.doneDescription }}</p>
          </div>
        </div>
      </div>
    </div>

  </div>
</template>

<style scoped>

</style>