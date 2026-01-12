<script lang="ts" setup>
import { ref } from 'vue'
import Button from 'primevue/button'
import { useToast } from 'primevue/usetoast'
import { itemService } from '@/api/itemService'
import { Item } from '@/types/item'
import type { WishList } from '@/types/list'
import { Textarea } from 'primevue'

const props = defineProps<{
  visible: boolean,
  listId: string,
  item: Item
}>()

console.log("DoneForm props:", props.item);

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
    console.log("Marking item as done with comment:", props.item, form.value.comment);
    try {
        await itemService.markAsDone(props.listId, props.item.id, form.value.comment)
        console.log("Item marked as done successfully");
        toast.add({ severity: 'success', summary: 'Succès', detail: 'Le wish a été marqué comme fait', life: 3000 })
        emit('saved')
        emit('update:visible', false)
    } catch (e: any) {
        console.error("Error marking item as done:", e);
        toast.add({ severity: 'error', summary: 'Erreur', detail: e?.response?.data?.msg || 'Impossible de marquer le wish comme fait', life: 3000 })
    } finally {
        loading.value = false
    }
}
</script>

<template>
    <form @submit.prevent="onSubmit"
        class="rounded-lg">

        <p class="mb-2 font-semibold">
            En validant ce cadeau, vous indiquez à tous le monde que c'est vous qui allez l'offrire !
            L'idée reste visible sur la liste, mais elle est marquée comme déjà prise.
        </p>
        <div class="h-px bg-black/10 w-full my-4"></div>
        <div class="mb-4">
            <label for="comment"
                class="block text-sm font-medium mb-2">Commentaire (optionnel)</label>
            <Textarea id="comment"
                v-model="form.comment"
                rows="4"
                class="w-full p-2 border border-gray-300 rounded" />
            <p> <i class="pi pi-info-circle mr-2 text-xs"></i>Le commentaire sera visible par tous les membres de la
                liste.</p>
        </div>
        <div class="flex flex-row items-center gap-2">
            <Button type="button"
                label="Annuler"
                severity="secondary"
                class="w-full"
                @click="emit('update:visible', false)" />
            <Button type="submit"
                label="Valider mon choix"
                :loading="loading"
                class="w-full"
/>
        </div>
    </form>     
</template>