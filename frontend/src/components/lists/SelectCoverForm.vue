<script setup lang="ts">
import CoverImagesProvider from '@/utils/CoverImagesProvider';
import { ref } from 'vue';
import InputText from 'primevue/inputtext';
import Button from 'primevue/button';

const coverImages = CoverImagesProvider.getAllCoverImages();
// Define update emit
const emit = defineEmits<{
    (e: 'select', imageUrl: string): void
}>()

const customUrl = ref('');

</script>

<template>
    <div class="flex flex-col gap-4 ">
        <!-- grif of all image -->
        <div class="grid grid-cols-3">
            <div v-for="(image, index) in coverImages" :key="index" class="p-2">
                <img 
                    :src="image" 
                    alt="Cover Image" 
                    class="w-full h-auto rounded-lg cursor-pointer hover:scale-105 transition-transform duration-200" 
                    @click="emit('select', image)"
                />
            </div>
        </div>
        <div class="flex flex-row items-center justify-start gap-2">
            <span class="text-sm text-black/50">Ou</span>
            <span class="h-px bg-black/10 w-full"></span>
        </div>
        <div>
            <label class="block text-md text-black/80">Utiliser une URL personnalisée</label>
            <div class="flex flex-row gap-2">
                <InputText 
                v-model="customUrl"
                type="url" 
                placeholder="Entrez l'URL de l'image" 
                class="w-full mt-2" 
                @keyup.enter="emit('select', customUrl)"
                />
                <Button 
                label="Valider" 
                size="small"
                class="mt-2"
                @click="emit('select', customUrl)"
                />
            </div>
        </div>
    </div>
</template>