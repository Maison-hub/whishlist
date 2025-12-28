<script setup lang="ts">
import {Wish} from "../../types/wish.ts";

interface Props{
  wish:Wish
}
const props = defineProps<Props>()

const emits = defineEmits<{
  (e: 'toggle'): void
  (e: 'remove'): void
  (e: 'edit',wish:Wish): void
}>()
</script>

<template>
  <div class="flex items-center justify-between p-4 bg-white rounded-lg shadow-sm hover:shadow-md transition">
    <Checkbox :modelValue="wish.done"
                @update:modelValue="emits('toggle')"
                binary />
      <span
          :class="[
          props.wish.done
            ? 'line-through opacity-50 text-red-800'
            : 'font-medium text-red-800'
        ]"
      >
        {{ props.wish.text }}
      </span>
    <Button
      icon="pi pi-pencil"
      severity="warning"
      rounded
      class="bg-blue-500 text-white hover:bg-blue-700 focus:outline-none"
      @click="emits('edit',props.wish)"></Button>
    <Button
        icon="pi pi-trash"
        severity="danger"
        rounded
        class="bg-red-500 text-white px-2 z-10"
        @click="emits('remove')">
    </Button>
  </div>

</template>

<style scoped>

</style>