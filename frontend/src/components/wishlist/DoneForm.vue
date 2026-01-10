<script lang="ts" setup>
import { ref } from 'vue'
import Button from 'primevue/button'
import { useToast } from 'primevue/usetoast'
import { itemService } from '@/api/itemService'
import { Item } from '@/types/item'
import type { WishList } from '@/types/list'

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
    comment: '',
    rating: null as number | null,
    giftedAt: new Date()
    })
const onSubmit = async () => {
    loading.value = true
    try {
        await itemService.markAsDone(props.listId, props.item.id, {
            comment: form.value.comment,
            rating: form.value.rating,
            giftedAt: form.value.giftedAt
        })
        toast.add({ severity: 'success', summary: 'Succès', detail: 'Le wish a été marqué comme fait', life: 3000 })
        emit('saved')
        emit('update:visible', false)
    } catch (e: any) {
        toast.add({ severity: 'error', summary: 'Erreur', detail: e?.response?.data?.msg || 'Impossible de marquer le wish comme fait', life: 3000 })
    } finally {
        loading.value = false
    }
}
</script>

<template>
    <form @submit.prevent="onSubmit" class="p-6 bg-white rounded-lg shadow-md w-96">
      <h2 class="text-xl font-semibold mb-4">Marquer comme fait</h2>
      <div class="mb-4">
        <label for="comment" class="block text-sm font-medium mb-2">Commentaire (optionnel)</label>
        <Textarea
          id="comment"
          v-model="form.comment"
          class="w-full"
          placeholder="Ajouter un commentaire..."
          rows="4"
        />
      </div>
      <div class="mb-4">
        <label for="rating" class="block text-sm font-medium mb-2">Note (optionnel)</label>
        <InputNumber
          id="rating"
          v-model="form.rating"
          class="w-full"
          :min="1"
          :max="5"
          placeholder="Donner une note de 1 à 5"
        />
      </div>
      <div class="mb-4">
        <label for="giftedAt" class="block text-sm font-medium mb-2">Date d'offrande</label>
        <Calendar
          id="giftedAt"
          v-model="form.giftedAt"
          class="w-full"
          date-format="dd/mm/yy"
          show-icon
          :max-date="new Date()"
        />
      </div>
      <div class="flex justify-end gap-2">
        <Button
          label="Annuler"
          size="small"
          severity="secondary"
          variant="outlined"
          @click="emit('update:visible', false)"
        />
        <Button
          label="Valider"
          size="small"
          type="submit"
          :loading="loading"
        />
      </div>
    </form>     
</template>