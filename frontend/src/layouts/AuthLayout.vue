<template>
  <div class="min-h-screen bg-gradient-to-br from-blue-100 to-blue-300 flex flex-col">
    <AppNavbar />
    <main class="flex-1 flex items-center justify-center px-4">
      <div class="w-3xl">
        <slot />
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import AppNavbar from "../components/ui/AppNavbar.vue"
</script>
