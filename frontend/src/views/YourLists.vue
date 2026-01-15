<script setup lang="ts">
import { ref, onMounted } from 'vue';
import Button from 'primevue/button';
import Skeleton from 'primevue/skeleton';
import AppLayout from '../layouts/AppLayout.vue';
import ListForm from '@/components/lists/ListForm.vue';
import listService from '@/api/listService';
import { WishList } from '@/types/list';
import ListCard from '@/components/lists/ListCard.vue';
import userService from "@/api/userService.ts";


const owned_lists = ref<WishList[]>([]);
const shared_lists = ref<WishList[]>([]);
const loading = ref(true);
const showListForm = ref(false);
const selectedList = ref<WishList | undefined>();
const showDialog = ref(false)
const user = ref(null)
const showAddListDialog = () => {
    showListForm.value = true;
};


onMounted(async () => {
  try {
    const me = await userService.getMe()
    user.value = me
  } catch (err) {
    // pas connecté
    showDialog.value = true
  } finally {
    await fetchLists()
    loading.value = false
  }
})

const fetchLists = async () => {
    console.log("Fetching lists...");
  try {
    loading.value = true;
    const response = await listService.getAll();
    owned_lists.value = response.owned_lists;
    shared_lists.value = response.shared_lists;
  } catch (error) {
    console.error('Error fetching lists:', error);
  } finally {
    loading.value = false;
  }
};

const editList = (list: WishList) => {
    selectedList.value = list;
    showListForm.value = true;
};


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

            <div v-else-if="owned_lists.length > 0" class="w-full flex justify-start flex-row flex-wrap gap-4 items-start">
                <!-- <Card v-for="list in lists" :key="list.id" class="list-card">
                    <template #title>{{ list.name }}</template>
                    <template #content>
                    </template>
                </Card> -->
                <ListCard
                v-for="list in owned_lists" 
                :key="list.id" 
                :list="list"
                @edit="editList(list)"
                />
                <div class="h-full flex items-center justify-center">
                    <Button 
                    icon="pi pi-plus" 
                    label="Créer une liste" 
                    @click="selectedList = undefined; showAddListDialog()"
                    />
                </div>
            </div>

            <div v-else class="empty-state w-full flex flex-col items-center justify-center gap-4 p-6">
                <p>No lists yet. Create your first one!</p>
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


