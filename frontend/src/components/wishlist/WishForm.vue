<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import InputText from 'primevue/inputtext'
import Button from 'primevue/button'
import { useToast } from 'primevue/usetoast'
import { itemService } from '@/api/itemService'
import { Item } from '@/types/item'
import { WishList } from '@/types/list'
import { InputGroupAddon, Textarea } from 'primevue'
import { describe } from 'node:test'

// list?: WishList,
const props = defineProps<{
  visible: boolean,
  listId: string,
  item: Item
}>()

const emit = defineEmits<{
  (e: 'update:visible', value: boolean): void
  (e: 'saved'): void
}>()

const toast = useToast()
const loading = ref(false)
const form = ref({ 
  name: '',
  price: '',
  picture: '',
  description: ''
})

const isEditing = computed(() => Boolean(props.item))

watch(
  () => props.item,
  (newItem) => {
    if (newItem) {
      form.value = {
        name: newItem.name,
        picture: newItem.picture || '',
        price: newItem.price != null ? newItem.price : '',
        description: newItem.description ?? ''
      }
    } else {
        form.value = { name: '', picture: '', price: '', description: '' }
    }
  },
  { immediate: true }
)

const submitForm = async () => {
  if (!form.value.name.trim()) {
    toast.add({ severity: 'warn', summary: 'Nom requis', detail: 'Le nom du wish est obligatoire', life: 2500 })
    return        
  }

  loading.value = true
  try {
    console.log("Submitting form for list ID:", props.listId, "with item:", props.item?.id);
    if (props.item && props.listId) {
      await itemService.update(props.listId, props.item.id, {
        name: form.value.name,
        picture: form.value.picture || undefined,
        price: form.value.price ? form.value.price : undefined,
        description: form.value.description || undefined,
      })
      toast.add({ severity: 'success', summary: 'Succès', detail: 'Wish mise à jour', life: 3000 })
    } else {
      console.log("Creating wish for list ID:", props.listId);
      await itemService.create(
        props.listId,
        {
          name: form.value.name,
          picture: form.value.picture || undefined,
          price: form.value.price ? form.value.price : undefined,
          description: form.value.description || undefined,
        }
      )
      toast.add({ severity: 'success', summary: 'Succès', detail: 'Wish créée', life: 3000 })
    }

    emit('saved')
    emit('update:visible', false)
    form.value = { 
      name: '',
      picture: '',
      price: '',
      description: ''
    }
    // form.value = { name: '', description: '' }
  } catch (error) {
    console.error(error)
    toast.add({ severity: 'error', summary: 'Erreur', detail: `Problème lors de la ${ props.item? 'mise à jour' : 'création' } de la wish`, life: 3000 })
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
    <form @submit.prevent="submitForm" class="space-y-4">
      <div>
        <!-- Show image and error if image not reachable -->
        <div v-if="form.picture" class="mb-2">
          <div v-if="showImageError">
            <p class="text-red-500 text-sm mb-2">L'image ne peut pas être chargée.</p>
          </div>
          <img
          :src="form.picture"
          alt="Image du wish"
          class="w-32 h-32 object-cover rounded"
          @error="showImageError"
          />
        </div>

        <label for="name" class="block text-sm font-medium mt-4 mb-2">Nom</label>
        <InputText
          id="name"
          v-model="form.name"
          class="w-full mb-2"
          placeholder="Nom du wish"
          required
        />
        
        <label for="image" class="block text-sm font-medium mt-4 mb-2">Image (URL)</label>
        <InputText
        id="picture"
        v-model="form.picture"
        class="w-full mb-2"
        placeholder="URL de l'image (optionnel)"
        />
      
        <label for="price" class="block text-sm font-medium mt-4 mb-2">Prix</label>
        <InputGroup>
          <InputText
            id="price"
            v-model="form.price"
            class="w-full mt-2"
            placeholder="Prix du wish (optionnel)"
          />
          <InputGroupAddon>€</InputGroupAddon>
        </InputGroup>

        <label for="description" class="block text-sm font-medium mt-4 mb-2">Description</label>
        <Textarea
          id="description"
          v-model="form.description"
          class="w-full"
          placeholder="Description (optionnel)"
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

