<script setup lang="ts">
import { Item } from "@/types/item.ts";
import { ref } from 'vue';
import itemService from "@/api/itemService";
import { useToast } from 'primevue/usetoast';
import { useUserStore } from '@/stores/userStore';
import { useConfirm } from 'primevue/useconfirm';
import Checkbox from 'primevue/checkbox';

interface Props{
  item: Item
  isOwner: boolean
  listId: string
}
const props = defineProps<Props>()

const emits = defineEmits<{
  (e: 'toggle'): void
  (e: 'remove'): void
  (e: 'edit', item: Item): void
  (e: 'updated'): void
}>()

const userStore = useUserStore()
const toast = useToast()
const confirm = useConfirm()
const loading = ref(false)
const isChecked = ref(props.item.isDone)

const undoDone = () => {
  console.log("Requesting undo done for item:", props.item);
  confirm.require({
    message: 'Êtes-vous sûr de vouloir retirer votre "pris" ?',
    header: 'Confirmation',
    icon: 'pi pi-exclamation-triangle',
    rejectProps: {
      label: 'Annuler',
      severity: 'secondary',
      outlined: true
    },
    acceptProps: {
      label: 'Oui, retirer',
      severity: 'danger'
    },
    accept: async () => {
      await undoDoneItem()
    }
  })
}

const undoDoneItem = async () => {
  loading.value = true
  try {
    await itemService.undoDone(props.listId, props.item.id)
    isChecked.value = false
    toast.add({
      severity: 'success',
      summary: 'Succès',
      detail: 'Vous avez retiré votre "pris"',
      life: 3000
    })
    emits('updated')
  } catch (err) {
    console.error('Erreur:', err)
    isChecked.value = true // Remet le checkbox si erreur
    toast.add({
      severity: 'error',
      summary: 'Erreur',
      detail: 'Impossible de retirer le "pris"',
      life: 3000
    })
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div>
    <div
      :class="`flex justify-between items-center p-4 bg-white rounded-lg shadow-sm transition ${props.item.isDone ? '' : 'hover:shadow-md'}`">
      <div :class="` flex flex-row items-center gap-4 relative ${props.item.isDone ? 'opacity-50' : ''}`">
        <div v-if="props.item.picture">
          <img :src="props.item.picture"
            alt="Image du wish"
            class="w-32 h-32 object-cover rounded mb-2" />
        </div>
        <div class="flex flex-col gap-2 items-start">
          <div class="flex flex-row items-baseline gap-2">
            <span :class="` font-bold text-2xl ${props.item.isDone ? 'line-through' : ''}`">
              {{ props.item.name }}
            </span>
            <span v-if="props.item.price"
              class="font-light italic opacity-60 text-sm">
              {{ props.item.price }} €
            </span>
          </div>
          <p class="opacity-60">
            {{ props.item.description }}
          </p>
        </div>
      </div>
      <div v-if="props.isOwner"
        class="flex flex-row items-start gap-2">
        <Button icon="pi pi-pencil"
          severity="secondary"
          @click="emits('edit', props.item)"></Button>
        <Button icon="pi pi-trash"
          severity="danger"
          variant="outlined"
          @click="emits('remove')">
        </Button>
      </div>
      <div v-else
        class="ml-4 flex flex-row items-center gap-2 opacity-100">

        <!-- <Checkbox v-if="props.item.isDone && props.item.doneUser?.id === userStore.user?.id"
          v-model="isChecked"
          :binary="true"
          :disabled="loading"
          @change="handleCheckboxChange($event)"
          title="Décochez pour retirer votre 'pris'" /> -->

        <Button v-if="props.item.isDone && props.item.doneUser?.id === userStore.user?.id"
          label="Ne plus prendre"
          @click="undoDone"
          icon="pi pi-times"
          iconPos="right" />

        <Button v-else-if="!props.item.isDone"
          label="je prend ça"
          @click="emits('toggle')"
          variant="outlined" />
      </div>

    </div>
    <div v-if="!props.isOwner">
      <div v-if="props.item.isDone">
        <div class="flex flex-col gap-2 items-end mr-4 pt-2">
          <div class="flex flex-row items-center justify-start gap-2">
            <p>Pris par</p>
            <span class="font-bold">
              {{ userStore.user.email == props.item.doneUser?.email ? 'vous' : props.item.doneUser?.username }}
            </span>
            <div class="rounded-full bg-gray-300 w-8 h-8">
              <img :src="props.item.doneUser?.picture"
                alt="avatar"
                class="w-8 h-8 rounded-full object-cover" />
            </div>
          </div>
          <div v-if="props.item.doneDescription"
            class="py-2 px-3 mr-4 rounded-b-lg rounded-tl-lg bg-white flex flex-col gap-1 shadow-md">
            <p class="text-xs opacity-50">Commentaire :</p>
            <p>{{ props.item.doneDescription }}</p>
          </div>
        </div>
      </div>
    </div>

  </div>
</template>

<style scoped>

</style>