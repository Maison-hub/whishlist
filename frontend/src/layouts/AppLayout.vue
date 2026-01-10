<template>
  <div class="min-h-screen flex flex-col">
    <NavBar />
    <Toast position="top-right" />
    <main>
      <slot />
    </main>
  </div>
</template>

<script setup lang="ts">
import NavBar from "../components/ui/NavBar.vue";
import AppNavbar from "../components/ui/AppNavbar.vue";
</script>
