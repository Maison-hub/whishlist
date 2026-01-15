<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import InputText from 'primevue/inputtext'
import Button from 'primevue/button'
import { useToast } from 'primevue/usetoast'
import { listService } from '@/api/listService'
import { WishList } from '@/types/list'
import CoverImagesProvider from '@/utils/CoverImagesProvider'
import { on } from 'events'
import SelectCoverForm from './SelectCoverForm.vue'

const props = defineProps<{
  visible: boolean
  list?: WishList
}>()

const emit = defineEmits<{
  (e: 'update:visible', value: boolean): void
  (e: 'saved'): void
}>()

onMounted(() => {
  // Get a random cover image when creating a new list
  if (!props.list) {
    const randomImage = CoverImagesProvider.getRandomCoverImage()
    form.value.picture = randomImage
  }
  console.log("ListForm mounted with list:", props.list)
})

const toast = useToast()
const loading = ref(false)
const showingCoverSelector = ref(false)
const form = ref({ 
  picture:'',
  name: ''
})
// const form = ref({ name: '', description: '' })
const isEditing = computed(() => Boolean(props.list))

watch(
  () => props.list,
  (newList) => {
    if (newList) {
      form.value = {
        name: newList.name,
        picture: newList.picture ?? ''
        // description: newList.description ?? ''
      }
    } else {
        form.value = { name: '', picture: ''}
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
        picture: form.value.picture || undefined,
        // description: form.value.description || undefined,
      })
      toast.add({ severity: 'success', summary: 'Succès', detail: 'Liste mise à jour', life: 3000 })
    } else {
      await listService.create({
        name: form.value.name,
        picture: form.value.picture || undefined,
        // description: form.value.description || undefined,
      })
      toast.add({ severity: 'success', summary: 'Succès', detail: 'Liste créée', life: 3000 })
    }

    emit('saved')
    emit('update:visible', false)
    form.value = { name: '', picture: '' }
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
  <div>
    <Dialog
      v-model:visible="showingCoverSelector"
      header="Changer l'image "
      :style="{ width: '800px' }"
    >
      <SelectCoverForm
        @select="(imageUrl: string) => {
          form.picture = imageUrl
          showingCoverSelector = false
        }"
      />
      <div class="pt-4 flex flex-row justify-end">
        <Button
        label="Fermer"
        severity="secondary"
        variant="outlined"
        @click="showingCoverSelector = false"
        />
      </div>
    </Dialog>
    <form @submit.prevent="submitForm" class="space-y-4">
      <div>
        <div class="relative">
          <div class="absolute top-2 right-2">
            <Button
              icon="pi pi-sync"
              size="small"
              label="Changer l'image"
              severity="secondary"
              @click="showingCoverSelector = true"
            />
          </div>
          <img 
            v-if="form.picture" 
            :src="form.picture" 
            alt="Cover Image" 
            class="w-full h-42 object-cover rounded-md mb-2" 
          />
          <div v-else class="w-full h-42 bg-gray-200 flex items-center justify-center rounded-md mb-2">
            <i class="pi pi-image text-4xl text-gray-400"></i>
          </div>
        </div>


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
        <!-- <Button
            label="Annuler"
            size="small"
            severity="secondary"
            variant="outlined"
            @click="emit('update:visible', false)"
        /> -->
        <Button
            label="Enregistrer"
            size="small"
            type="submit"
            :loading="loading"
        />
        </div>
    </form>
  </div>
</template>

