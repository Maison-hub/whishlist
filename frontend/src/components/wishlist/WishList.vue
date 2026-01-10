<script lang="ts" setup>
import { computed, onMounted, ref } from "vue"
import InputText from "primevue/inputtext"
import Button from "primevue/button"
import { Wish } from "../../types/wish.ts"
import WishCard from "./WishCard.vue";
import {useToast} from "primevue";
import itemService from "@/api/itemService.ts";
import { useRoute } from "vue-router";
import type { Item } from '@/types/item'
import WishForm from "./WishForm.vue";
import { WishList } from "@/types/list.ts";


const route = useRoute();
const newItem = ref<string>("")
const wishes = ref<Item[]>([])
const filterStatus = ref<'all' | 'done' | 'notDone'>('all')
const sortBy = ref<'date' | 'alphabet'>('date')
const toast = useToast()
const listId = Array.isArray(route.params.listId) ? route.params.listId[0] : route.params.listId;

interface Props {
  list: WishList
}
const props = defineProps<Props>()

const fetchItems = async () => {
  if (!listId) return
  const items = await itemService.getByList(listId)
  wishes.value = items
}

onMounted(async () => {
  try {
    await fetchItems()
  } catch (err) {
    toast.add({
      severity: 'error',
      summary: 'Erreur',
      detail: 'Impossible de charger les wishes',
      life: 3000
    })
  }
})

const selectedItem = ref<Item | undefined>(undefined)
const showItemForm = ref(false)

const showForm = (item?: Item) => {
  selectedItem.value = item
  showItemForm.value = true
}

const showDoneForm = ref(false)

const removeItem = async (index: string) => {
  // wishes.value.splice(index, 1)
  await itemService.remove(listId, index)
  await fetchItems()
}

</script>

<template>
  <div class="p-6 space-y-6 px-[10vw]">
    <Dialog v-model:visible="showItemForm"
      header="Ajouter un wish"
      :modal="true"
      :closable="true"
      :style="{ width: '400px' }">
      <!-- :list="showItemDialog" -->
      <WishForm :visible="showItemForm"
        :item="selectedItem"
        :list-id="listId"
        @saved="fetchItems(); showItemForm = false"
        @update:visible="showItemForm = $event" />
    </Dialog>



<div class="flex gap-2">
      <!-- <div class="flex justify-end">
        <Button label="Exporter en PDF"
          icon="pi pi-file-pdf"
          severity="danger"
          @click="exportPdf" />
      </div> -->
      <!-- <InputText v-model="newItem"
        placeholder="Ajouter un wish..."
        class="flex-1" /> -->
      <Button icon="pi pi-plus"
        label="Ajouter"
        @click="selectedItem = undefined; showForm()" />
    </div>
    <div v-if="wishes.length === 0"
      class="text-center text-gray-400 mt-10 space-y-2">
      <div class="text-5xl">🎁</div>
      <p class="text-lg">Aucun souhait pour l’instant</p>
      <p class="text-sm">Ajoute ton premier cadeau ✨</p>
      <div>
        <Button icon="pi pi-plus"
          label="Ajouter"
          @click="selectedItem = undefined; showForm()" />
      </div>
    </div>
    <!-- <div v-else
      class="space-y-3">
      <div class="flex gap-4 mb-4">
        <Dropdown v-model="filterStatus"
          :options="[
            { label: 'Tous', value: 'all' },
            { label: 'Faits', value: 'done' },
            { label: 'Non faits', value: 'notDone' }
          ]"
          placeholder="Filtrer" />

        <Dropdown v-model="sortBy"
          :options="[
            { label: 'Date ajout', value: 'date' },
            { label: 'Alphabetique', value: 'alphabet' }
          ]"
          placeholder="Trier" />
      </div> -->

    <!-- @toggle="wish.done = !wish.done" -->
    <WishCard v-for="item in wishes"
      :key="item.id"
      :item="item"
      :is-owner="list.isOwner"
      @remove="removeItem(item.id)"
      @edit="showForm(item)"
      @toggle="" />

  </div>
  <!-- </div> -->

</template>
