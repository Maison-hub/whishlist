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
import DoneForm from "@/components/wishlist/DoneForm.vue";
import { useUserStore } from "@/stores/userStore.ts";
import StatsEmbed from "@/components/lists/StatsEmbed.vue";


const userStore = useUserStore();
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
const displayDoneForm = (item: Item) => {
  selectedItem.value = item
  showDoneForm.value = true
}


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

    <Dialog v-model:visible="showDoneForm"
      header="Marquer comme fait"
      :modal="true"
      :closable="true"
      :style="{ width: '600px' }">
      <!-- :list="showItemDialog" -->
      <DoneForm :visible="showDoneForm"
        :item="selectedItem"
        :list-id="listId"
        @saved="fetchItems(); showDoneForm = false"
        @update:visible="showDoneForm = $event"
        @needFetchLists="fetchItems()" 
        />
    </Dialog>
    <div class="flex gap-2">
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
    <WishCard v-for="item in wishes"
      :key="item.id"
      :item="item"
      :is-owner="props.list?.isOwner"
      :list-id="listId"
      @remove="removeItem(item.id)"
      @edit="showForm(item)"
      @toggle="displayDoneForm(item)"
      @updated="fetchItems()" />
    <div class="pt-8 flex flex-col gap-4">
      <!-- <hr class="opacity-10"/> -->
      <div class="h-px w-full bg-black/10"></div>
      <span class="text-lg font-semibold text-black/50">Statistiques</span>
    </div>
    <StatsEmbed :listId="listId" />
  </div>
</template>
