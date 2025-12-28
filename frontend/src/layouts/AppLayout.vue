<template>
  <div class="min-h-screen bg-gray-700 flex flex-col">
    <AppNavbar />
    <Toast position="top-right" />
    <main class="flex-1 flex justify-center px-4 py-10">
      <div class="w-3xl">
        <slot />
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import AppNavbar from "../components/ui/AppNavbar.vue";
</script>
