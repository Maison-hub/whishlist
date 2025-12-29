<script setup lang="ts">
import {Wish} from "../types/types.ts";

interface Props{
  wish:Wish
}
const props = defineProps<Props>()
</script>

<template>
  <div class="flex items-center gap-4">
    <Checkbox v-model="props.wish.done" binary />
    <span
        :class="[
        props.wish.done
          ? 'line-through opacity-50'
          : 'font-medium text-red-800'
      ]"
    >
      {{ props.wish.text }}
    </span>
  <Button
      icon="pi pi-trash"
      severity="danger"
      rounded
      class="bg-red-500 text-white px-2 z-10">
  </Button>
  </div>

</template>

<style scoped>

</style>