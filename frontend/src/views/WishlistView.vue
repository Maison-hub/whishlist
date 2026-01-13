<template>
  <AppLayout>
    <div>
      <div v-if="list"
        class="p-5 flex items-center justify-between border-b border-gray-200 ">
        <div>
          <Button label="Retour à mes listes"
            icon="pi pi-arrow-left"
            severity="primary"
            variant="text"
            rounded
            @click="$router.push({ name: 'lists' })"
            size="small"
            class="mb-2"
            to="/lists" />
          <h1 class="text-4xl font-bold">
            {{ list.name }}
          </h1>
          <span class="text-sm text-black/50">
            Créée par
            <span class="font-bold text-black/80">
              {{ list.isOwner ? "vous" : list.owner.username }}
            </span>
            le {{ formatDate(list.created_at) }}
          </span>
        </div>
        <div class="flex flex-col items-start">
          <div class="flex flex-row items-center gap-2">
            <Button label="Exporter en PDF"
              icon="pi pi-file-pdf"
              severity="secondary"
              variant="outlined"
              @click="exportPdf" />
            <Button label="Partager"
              icon="pi pi-share-alt"
              severity="primary"
              :disabled="!list.isOwner"
              variant="outlined"
              @click="openShareDialog()" />
          </div>
        </div>
        <Dialog v-model:visible="showShareForm"
          header="Partager la liste"
          :modal="true"
          :closable="true">
          <ShareForm :list-id="list.id" />
          <!-- Share form content goes here -->

        </Dialog>
      </div>
    </div>
    <WishList :list="list" />
  </AppLayout>
</template>

<script setup lang="ts">
import { onMounted, ref } from "vue";
import WishList from "../components/wishlist/WishList.vue";
import AppLayout from "../layouts/AppLayout.vue";
import listService from "@/api/listService";
import { useRoute, useRouter } from "vue-router";
import { useToast } from "primevue/usetoast";
import { open } from "fs";
import ShareForm from "@/components/share/ShareForm.vue";

const showShareForm = ref(false);

const openShareDialog = () => {
  showShareForm.value = true;
};

const route = useRoute();
const router = useRouter();
const loadingList = ref(false);
const list = ref();
const toast = useToast();

onMounted(async () => {
  // Just to test the list service
  loadingList.value = true;
  list.value = await listService.getById(route.params.listId as string);
});

const formatDate = (dateString) => {
  const date = new Date(dateString);
  return new Intl.DateTimeFormat('fr-FR', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric'
  }).format(date);
};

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