<template>
  <div class="min-h-screen bg-surface-200 flex flex-col">
    <NavBar />
    <main class="flex-1 flex items-center justify-center px-4">
      <div class="w-3xl">
        <slot />
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import NavBar from "../components/ui/NavBar.vue";
</script>
