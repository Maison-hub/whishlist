<script setup lang="ts">
import { ref, onMounted } from 'vue'
import AutoComplete from 'primevue/autocomplete'
import Button from 'primevue/button'
import Chip from 'primevue/chip'
import { useToast } from 'primevue/usetoast'
import userService, { type PublicUser } from '@/api/userService'

const props = defineProps<{
	listId: string
}>()

const toast = useToast()

const query = ref('')
const suggestions = ref<PublicUser[]>([])
const selectedUsers = ref<PublicUser[]>([])
const sharedUsers = ref<PublicUser[]>([])
const loadingShare = ref(false)
const loadingSharedList = ref(false)

const fetchSharedUsers = async () => {
	loadingSharedList.value = true
	try {
		const users = await userService.getSharedUsers(props.listId)
		sharedUsers.value = users
	} catch (e: any) {
		toast.add({ severity: 'error', summary: 'Erreur', detail: e?.response?.data?.msg || 'Impossible de charger les partages', life: 3000 })
	} finally {
		loadingSharedList.value = false
	}
}

onMounted(() => {
	fetchSharedUsers()
})

const completeSearch = async (event: { query: string }) => {
	const q = event.query?.trim()
	if (!q || q.length < 2) {
		suggestions.value = []
		return
	}
	try {
		const results = await userService.search(q)
		// Exclure ceux déjà sélectionnés ou déjà partagés
		const selectedIds = new Set(selectedUsers.value.map(u => u.id))
		const sharedIds = new Set(sharedUsers.value.map(u => u.id))
		suggestions.value = results.filter(u => !selectedIds.has(u.id) && !sharedIds.has(u.id))
	} catch (e: any) {
		suggestions.value = []
	}
}

const removeSelected = (userId: number) => {
	selectedUsers.value = selectedUsers.value.filter(u => u.id !== userId)
}

const shareSelected = async () => {
	if (!selectedUsers.value.length) {
		toast.add({ severity: 'warn', summary: 'Attention', detail: 'Sélectionnez au moins un utilisateur', life: 2500 })
		return
	}
	loadingShare.value = true
	try {
		const userIds = selectedUsers.value.map(u => u.id)
		const res = await userService.shareList(props.listId, userIds)
		await fetchSharedUsers()
		selectedUsers.value = []
		const okCount = res.shared?.length || 0
		const errCount = res.errors?.length || 0
		toast.add({ severity: 'success', summary: 'Partage mis à jour', detail: `${okCount} ajouté(s), ${errCount} en erreur`, life: 3000 })
	} catch (e: any) {
		toast.add({ severity: 'error', summary: 'Erreur', detail: e?.response?.data?.msg || 'Partage impossible', life: 3000 })
	} finally {
		loadingShare.value = false
	}
}

const unshare = async (userId: number) => {
	try {
		await userService.unshare(props.listId, userId)
		sharedUsers.value = sharedUsers.value.filter(u => u.id !== userId)
		toast.add({ severity: 'info', summary: 'Partage retiré', detail: 'Utilisateur retiré de la liste', life: 2500 })
	} catch (e: any) {
		toast.add({ severity: 'error', summary: 'Erreur', detail: e?.response?.data?.msg || 'Suppression impossible', life: 3000 })
	}
}
</script>

<template>
	<div class="space-y-6">
		<!-- Recherche et sélection -->
		<div class="bg-white/70 rounded-xl p-4 shadow">
			<h3 class="text-lg font-semibold mb-3">Partager la liste</h3>
			<p class="text-sm text-slate-600 mb-3">Recherchez par nom d'utilisateur ou email, sélectionnez plusieurs personnes, puis validez.</p>

			<AutoComplete
				v-model="selectedUsers"
				:suggestions="suggestions"
				multiple
				optionLabel="username"
				forceSelection
				class="w-full"
				placeholder="Rechercher des utilisateurs..."
				@complete="completeSearch"
			/>

			<div v-if="selectedUsers.length" class="mt-3 flex flex-wrap gap-2">
				<Chip
					v-for="u in selectedUsers"
					:key="u.id"
					:label="u.username"
					class="bg-slate-100 rounded-md!"
					removable
					@remove="removeSelected(u.id)"
				/>
			</div>

			<div class="mt-4 flex justify-end">
				<Button
					label="Partager"
					icon="pi pi-user-plus"
					:loading="loadingShare"
					class="p-button-sm"
					@click="shareSelected"
				/>
			</div>
		</div>

		<!-- Liste des utilisateurs déjà partagés -->
		<div class="bg-white/70 rounded-xl p-4 shadow">
			<h3 class="text-lg font-semibold mb-3">Déjà partagé avec</h3>
			<div v-if="loadingSharedList" class="text-sm text-slate-600">Chargement...</div>
			<div v-else>
				<div v-if="!sharedUsers.length" class="text-sm text-slate-600">Aucun utilisateur.</div>
                <ul v-else
                    class="divide-y divide-black/10">
              
					<li v-for="u in sharedUsers" :key="u.id" class="py-2 flex items-center justify-between">
						<div class="flex items-center gap-3">
							<img v-if="u.picture" :src="u.picture" alt="avatar" class="w-8 h-8 rounded-full object-cover" />
							<div>
								<div class="font-medium">{{ u.username }}</div>
								<div class="text-xs text-slate-500">{{ u.email }}</div>
							</div>
						</div>
						<Button label="Retirer" icon="pi pi-user-minus" class="p-button-text p-button-danger" @click="unshare(u.id)" />
					</li>
				</ul>
			</div>
		</div>
	</div>
</template>

<style scoped>
</style>
