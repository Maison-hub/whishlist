<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{
  listId: string
}>()

const iframeSrc = computed(() => {
  return `http://localhost:5001/embed/list/${props.listId}/stats`
})
</script>

<template>
  <div class="w-full h-[500px]">
    <iframe 
      :src="iframeSrc" 
      frameborder="0"
      class="stats-iframe w-full h-full border-none"
      title="Statistiques de la liste"
    ></iframe>
  </div>
</template>
