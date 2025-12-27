<template>
  <div class="min-h-screen bg-black-100">
    <AppNavbar />
    <main class="p-6">
      <slot />
    </main>
  </div>
</template>
<script setup lang="ts">
import AppNavbar from "../components/ui/AppNavbar.vue";
</script>