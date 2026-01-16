<script setup lang="ts">
import { useRouter } from 'vue-router';
import { WishList } from '@/types/list';
const props = defineProps<{
  list: WishList;
  isOwner?: boolean;
}>();

// emit edit event to open popup in parent component
const emit = defineEmits<{
  (e: 'edit', list: WishList): void;
  (e: 'delete', list: WishList): void;
}>();

const onEdit = () => {
  emit('edit', props.list);
};

const onDelete = () => {
  emit('delete', props.list);
};

const router = useRouter();

const navigateToList = () => {
  router.push(`/lists/${props.list.id}`);
};

</script>

<template>
  <div class="bg-white rounded-lg p-2 shadow-md hover:shadow-lg transition-shadow duration-200 cursor-pointer"
    @click="navigateToList">
    <div class="w-52 h-32 relative ">
      <div class="absolute right-1 top-1 flex space-x-2" v-if="props.isOwner">

        <!-- edit and delets button -->
        <Button @click.stop="onEdit" icon="pi pi-pencil" severity="secondary" class="p-button-sm absolute" />
        <Button @click.stop="onDelete" icon="pi pi-trash" severity="secondary" class="p-button-sm absolute" />
      </div>
      <div v-if="list.picture" class="w-full h-full">
        <img :src="list.picture" 
        alt="List Image" 
        class="w-full h-full object-cover rounded-[5px]" />
      </div>
      <div v-else class="w-full h-full bg-gray-200 flex items-center justify-center rounded-[5px]">
        <i class="pi pi-image text-4xl text-gray-400"></i>
      </div>
    </div>
    <div class="flex flex-col items-start justify-center px-2 py-2">
      <p class="font-semibold text-lg mt-2 text-gray-800">
        {{ list.name }}
      </p>
      <p class="text-sm text-gray-600" v-if="list?.description">
        {{ list?.description }}
      </p>

    </div>
  </div>
</template>