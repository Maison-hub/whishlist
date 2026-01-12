<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import InputText from 'primevue/inputtext'
import Button from 'primevue/button'
import { useToast } from 'primevue/usetoast'
import userService, { type PublicUser } from '@/api/userService'
import { useUserStore } from '@/stores/userStore'

const props = defineProps<{
  visible: boolean,
  user?: PublicUser
}>()

const emit = defineEmits<{
  (e: 'update:visible', value: boolean): void
  (e: 'saved'): void
}>()

const toast = useToast()
const loading = ref(false)
const form = ref({ 
  username: '',
  email: '',
  picture: '',
})

const isEditing = computed(() => Boolean(props.user?.id))

watch(
  () => props.user,
  (newUser) => {
    if (newUser) {
      form.value = {
        username: newUser.username || '',
        email: newUser.email || '',
        picture: newUser.picture || ''
      }
    } else {
      form.value = { username: '', email: '', picture: '' }
    }
  },
  { immediate: true }
)

const userStore = useUserStore()

const submitForm = async () => {
  if (!form.value.username.trim()) {
    toast.add({ severity: 'warn', summary: 'Nom requis', detail: 'Le nom d\'utilisateur est obligatoire', life: 2500 })
    return        
  }

  if (!form.value.email.trim()) {
    toast.add({ severity: 'warn', summary: 'Email requis', detail: 'L\'email est obligatoire', life: 2500 })
    return        
  }

  loading.value = true
  try {
    if (props.user?.id) {
      await userService.update(props.user.id, {
        username: form.value.username,
        email: form.value.email,
        picture: form.value.picture || undefined,
      })
      await userStore.fetchCurrentUser()
      toast.add({ severity: 'success', summary: 'Succès', detail: 'Profil mis à jour', life: 3000 })
    }

    emit('saved')
    emit('update:visible', false)
  } catch (error: any) {
    console.error(error)
    toast.add({ severity: 'error', summary: 'Erreur', detail: error?.response?.data?.msg || 'Problème lors de la mise à jour du profil', life: 3000 })
  } finally {
    loading.value = false
  }
}

const imageError = ref(false);

const showImageError = () => {
  imageError.value = true;
}
</script>

<template>
    <form @submit.prevent="submitForm" class="space-y-4 bg-white p-6 rounded-lg shadow-md">
      <div class="w-full">
        <!-- Show image and error if image not reachable -->
        <div class="mb-2 flex flex-col items-center justify-center ">
            <div v-if="form.picture">
                <div v-if="imageError">
                    <p class="text-red-500 text-sm mb-2">L'image ne peut pas être chargée.</p>
                </div>
                <img
                :src="form.picture"
                alt="Avatar du profil"
                class="w-32 h-32 object-cover rounded-full"
                @error="showImageError"
                />
            </div>
            <div v-else>
                <div class="w-32 h-32 object-cover rounded-full bg-surface-200 flex items-center justify-center">
                    <p class="text-gray-500 text-sm mb-2">Pas d'avatar</p>
                </div>
            </div>
        </div>

        <label for="username" class="block text-sm font-medium mt-4 mb-2">Nom d'utilisateur</label>
        <InputText
          id="username"
          v-model="form.username"
          class="w-full mb-2"
          placeholder="Nom d'utilisateur"
          required
        />
        
        <label for="email" class="block text-sm font-medium mt-4 mb-2">Email</label>
        <InputText
          id="email"
          v-model="form.email"
          class="w-full mb-2"
          type="email"
          placeholder="Email"
          required
        />

        <label for="picture" class="block text-sm font-medium mt-4 mb-2">Avatar (URL)</label>
        <InputText
          id="picture"
          v-model="form.picture"
          class="w-full mb-2"
          placeholder="URL de l'avatar (optionnel)"
        />
      </div>

      <div class="flex w-full justify-end items-center gap-3">  
        <Button
            label="Annuler"
            size="small"
            severity="secondary"
            variant="outlined"
            @click="emit('update:visible', false)"
        />
        <Button
            label="Enregistrer"
            size="small"
            type="submit"
            :loading="loading"
        />
        </div>
    </form>
</template>

<style scoped>
</style>

