<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import Dialog from 'primevue/dialog'
import InputText from 'primevue/inputtext'
import Button from 'primevue/button'
import { useToast } from 'primevue/usetoast'
import { listService } from '@/api/listService'
import { WishList } from '@/types/list'

const props = defineProps<{
  visible: boolean
  list?: WishList
}>()

const emit = defineEmits<{
  (e: 'update:visible', value: boolean): void
  (e: 'saved'): void
}>()

const toast = useToast()
const loading = ref(false)
const form = ref({ name: ''})
// const form = ref({ name: '', description: '' })
const isEditing = computed(() => Boolean(props.list))

watch(
  () => props.list,
  (newList) => {
    if (newList) {
      form.value = {
        name: newList.name,
        // description: newList.description ?? ''
      }
    } else {
        form.value = { name: ''}
        // form.value = { name: '', description: '' }
    }
  },
  { immediate: true }
)

const submitForm = async () => {
  if (!form.value.name.trim()) {
    toast.add({ severity: 'warn', summary: 'Nom requis', detail: 'Le nom de la liste est obligatoire', life: 2500 })
    return
  }

  loading.value = true
  try {
    if (props.list) {
      await listService.update(props.list.id, {
        name: form.value.name,
        // description: form.value.description || undefined,
      })
      toast.add({ severity: 'success', summary: 'Succès', detail: 'Liste mise à jour', life: 3000 })
    } else {
      await listService.create({
        name: form.value.name,
        // description: form.value.description || undefined,
      })
      toast.add({ severity: 'success', summary: 'Succès', detail: 'Liste créée', life: 3000 })
    }

    emit('saved')
    emit('update:visible', false)
    form.value = { name: ''}
    // form.value = { name: '', description: '' }
  } catch (error) {
    console.error(error)
    toast.add({ severity: 'error', summary: 'Erreur', detail: `Problème lors de la ${ props.list? 'mise à jour' : 'création' } de la liste`, life: 3000 })
  } finally {
    loading.value = false
  }
}
</script>

<template>
    <form @submit.prevent="submitForm" class="space-y-4">
      <div>
        <label for="name" class="block text-sm font-medium mb-2">Nom</label>
        <InputText
          id="name"
          v-model="form.name"
          class="w-full"
          placeholder="Nom de la liste"
          required
        />
      </div>

      <!-- <div>
        <label for="description" class="block text-sm font-medium mb-2">Description</label>
        <InputText
          id="description"
          v-model="form.description"
          class="w-full"
          placeholder="Description (optionnel)"
        />
      </div> -->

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

