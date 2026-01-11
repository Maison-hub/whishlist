<script setup lang="ts">
import AuthLayout from "../layouts/AuthLayout.vue";
import ProfileForm from "../components/auth/ProfileForm.vue";
import { onMounted, ref } from "vue";
import userService, { type PublicUser } from '@/api/userService'

const user = ref<PublicUser | null>(null);

const fetchMe = async () => {
    try {
        const me = await userService.getMe();
        user.value = me;
    } catch (e: any) {
        console.error("Erreur lors du chargement des informations utilisateur :", e);
    }
};

onMounted(() => {
    fetchMe();
});
</script>

<template>
  <AuthLayout>
    <ProfileForm :user="user" :visible="true" />
  </AuthLayout>
</template>
