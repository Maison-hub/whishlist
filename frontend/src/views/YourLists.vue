<script setup lang="ts">
import {ref, onMounted, computed} from 'vue';
import Button from 'primevue/button';
import Skeleton from 'primevue/skeleton';
import AppLayout from '../layouts/AppLayout.vue';
import ListForm from '@/components/lists/ListForm.vue';
import listService from '@/api/listService';
import { WishList } from '@/types/list';
import ListCard from '@/components/lists/ListCard.vue';
import {useUserStore} from "@/stores/userStore.ts";
import { useToast } from 'primevue/usetoast'


const owned_lists = ref<WishList[]>([]);
const shared_lists = ref<WishList[]>([]);
const loading = ref(true);
const showListForm = ref(false);
const selectedList = ref<WishList | undefined>();
const showDialog = ref(false)
const userStore = useUserStore()
const toast = useToast();
const showAddListDialog = () => {
    showListForm.value = true;
};


onMounted(async () => {
  const user = computed(() => userStore.user)
  if (!user.value) {
    showDialog.value = true;
  }
  else{
    await fetchLists()
  }
})

const fetchLists = async () => {
  try {
    loading.value = true;
    const response = await listService.getAll();
    owned_lists.value = response.owned_lists;
    shared_lists.value = response.shared_lists;
  } catch (error) {
  } finally {
    loading.value = false;
  }
};

const editList = (list: WishList) => {
    selectedList.value = list;
    showListForm.value = true;
};

async function deleteList(list:WishList){
  await listService.remove(list.id)
  toast.add({ severity: 'success', summary: 'Liste supprimée', detail: 'Liste supprimée de vos listes', life: 2500 })
  await fetchLists();
}


</script>

<template>
    <AppLayout>
      <Dialog header="Accès interdit" v-model:visible="showDialog" modal closable>
        <p>Vous devez être connecté pour accéder à cette page.</p>
        <div class="flex gap-2 mt-3">
          <router-link to="/login">

          <Button label="Se connecter" class="p-button-primary" />
          </router-link>
          <router-link to="/register">

          <Button label="Créer un compte" class="p-button-secondary" />
          </router-link>
        </div>
      </Dialog>
        <div class="py-8 px-16 your-lists">
            <Dialog 
                v-model:visible="showListForm" 
                header="Créer une nouvelle liste"
                :modal="true"
                :closable="true"
                :style="{ width: '400px' }"
            >
                <ListForm 
                    :visible="showListForm" 
                    :list="selectedList"
                    @saved="fetchLists(); showListForm = false"
                    @update:visible="showListForm = $event"
                />
            </Dialog>

            <div v-if="loading" class="skeleton-container">
                <Skeleton v-for="i in 3" :key="i" height="100px" class="mb-3" />
            </div>

            <div v-else-if="owned_lists.length > 0"
                class="flex flex-col gap-6 items-start">
                <div class="w-full flex justify-start flex-row flex-wrap gap-4 items-start">
                    <ListCard v-for="list in owned_lists"
                        :key="list.id"
                        :list="list"
                        @edit="editList(list)"
                              @delete="deleteList(list)"
                        :is-owner="true"
                        />
                </div>
                <div class="h-full flex items-center justify-center">
                    <Button icon="pi pi-plus"
                        label="Nouvelle liste"
                        @click="selectedList = undefined; showAddListDialog()" />
                </div>
            </div>

            <div v-else class="empty-state w-full flex flex-col items-center justify-center gap-4 p-6">
                <p>Pas encore de liste. Créez la première !</p>
                <Button 
                    icon="pi pi-plus" 
                    label="Créer une liste" 
                    @click="showAddListDialog"
                />
            </div>
        </div>

        <div class="w-full px-16">
            <div class="bg-black/20 h-px w-full"></div>
        </div>

        <div class="py-8 px-16 shared-lists">
            <h2 class="text-2xl font-bold mb-4">Listes partagées avec moi</h2>
            <div v-if="loading" class="skeleton-container">
                <Skeleton v-for="i in 3" :key="i" height="100px" class="mb-3" />
            </div>
            <div v-else-if="shared_lists.length > 0" class="w-full flex justify-start flex-row flex-wrap gap-4 items-start">
                <ListCard
                v-for="list in shared_lists" 
                :key="list.id" 
                :list="list"
                :is-owner="false"
                />
            </div>
            <div v-else class="empty-state w-full flex flex-col items-center justify-center gap-4 p-6">
                <p>Aucune liste partagée avec vous pour le moment.</p>
            </div>
        </div>

    </AppLayout>
</template>


