<template>
  <div class="p-6 space-y-6">

    <div class="flex gap-2">
      <div class="flex justify-end">
        <Button
            label="Exporter en PDF"
            icon="pi pi-file-pdf"
            severity="danger"
            @click="exportPdf"
        />
      </div>
      <InputText v-model="newItem" placeholder="Ajouter un wish..." class="flex-1" />
      <Button
          icon="pi pi-plus"
          label="Ajouter"
          class="bg-blue-800"
          @click="addItem"
      />
    </div>
    <div v-if="wishes.length === 0" class="text-center text-gray-400 mt-10 space-y-2">
      <div class="text-5xl">🎁</div>
      <p class="text-lg">Aucun souhait pour l’instant</p>
      <p class="text-sm">Ajoute ton premier cadeau ✨</p>
    </div>
    <div v-else class="space-y-3">
      <div class="flex gap-4 mb-4">
        <Dropdown v-model="filterStatus" :options="[
          { label: 'Tous', value: 'all' },
          { label: 'Faits', value: 'done' },
          { label: 'Non faits', value: 'notDone' }
        ]" placeholder="Filtrer" />

              <Dropdown v-model="sortBy" :options="[
          { label: 'Date ajout', value: 'date' },
          { label: 'Alphabetique', value: 'alphabet' }
        ]" placeholder="Trier" />
      </div>

      <WishCard
          v-for="(wish, index) in wishes"
          :key="index"
          :wish="wish"
          @toggle="wish.done = !wish.done"
          @remove="() => {
            wishes.splice(index, 1)
            toast.add({
              severity: 'info',
              summary: 'Supprimée',
              detail: 'La wish a été supprimée',
              life: 2000
            })
          }"
          @edit="updateWish(wish)"/>
      <Dialog v-model:visible="showEditDialog" header="Éditer la wish">
        <div class="space-y-4">
          <InputText v-model="wishBeingEdited!.text" placeholder="Titre" class="w-full"/>
        </div>
        <template #footer>
          <Button label="Annuler" icon="pi pi-times" class="p-button-text" @click="showEditDialog=false"/>
          <Button label="Enregistrer" icon="pi pi-check" @click="saveEdit"/>
        </template>
      </Dialog>

    </div>
  </div>

</template>

<script lang="ts" setup>
import {computed, ref} from "vue"
import InputText from "primevue/inputtext"
import Button from "primevue/button"
import { Wish } from "../../types/wish.ts"
import WishCard from "./WishCard.vue";
import {useToast} from "primevue";

const newItem = ref<string>("")
const wishes = ref<Wish[]>([])
const wishBeingEdited = ref<Wish>()
const showEditDialog = ref(false)
const filterStatus = ref<'all' | 'done' | 'notDone'>('all')
const sortBy = ref<'date' | 'alphabet'>('date')
const toast = useToast()

const addItem = () => {
  if (!newItem.value.trim()) {
    toast.add({
      severity: 'warn',
      summary: 'Champ vide',
      detail: 'Le texte de la wish est obligatoire',
      life: 3000
    })
    return
  }

  wishes.value.push({ text: newItem.value, done: false })
  newItem.value = ''

  toast.add({
    severity: 'success',
    summary: 'Ajoutée',
    detail: 'La wish a été ajoutée',
    life: 2000
  })
}


const filteredWishes = computed(() => {
  let list = [...wishes.value]

  if (filterStatus.value === 'done') list = list.filter(w => w.done)
  else if (filterStatus.value === 'notDone') list = list.filter(w => !w.done)

  if (sortBy.value === 'alphabet') {
    list.sort((a, b) => a.text.localeCompare(b.text))
  }

  return list
})
function updateWish(wish: Wish) {
  wishBeingEdited.value = {...wish}
  showEditDialog.value = true
}

function saveEdit() {
  const index = wishes.value.findIndex(w => w === wishes.value.find(wish => wish === wishBeingEdited.value) || -1)
  if (index !== -1) {
    wishes.value[index] = wishBeingEdited.value
  }
  showEditDialog.value = false
  toast.add({
    severity: 'success',
    summary: 'Mise à jour',
    detail: 'La wish a été modifiée',
    life: 2000
  })

}

const exportPdf = async () => {
  try {
    const response = await fetch('/api/wishes/export/pdf', {
      method: 'GET',
      // headers: { Authorization: `Bearer ${token}` } // plus tard
    })

    if (!response.ok) {
      throw new Error('Erreur lors de l’export')
    }


    const blob = await response.blob()
    const url = window.URL.createObjectURL(blob)

    const a = document.createElement('a')
    a.href = url
    a.download = 'wishlist.pdf'
    document.body.appendChild(a)
    a.click()

    document.body.removeChild(a)
    window.URL.revokeObjectURL(url)

    toast.add({
      severity: 'success',
      summary: 'Export réussi',
      detail: 'La wishlist a été exportée en PDF',
      life: 3000
    })
  } catch (err) {
    toast.add({
      severity: 'error',
      summary: 'Erreur',
      detail: 'Impossible de générer le PDF',
      life: 3000
    })
  }
}

</script>
