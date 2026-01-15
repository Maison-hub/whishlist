import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import authService from '../api/authService'

interface User {
  id: number
  username: string
  email?: string
}

export const useUserStore = defineStore('user', () => {
  const user = ref<User | null>(null)
  const isLoading = ref(false)
  const error = ref<string | null>(null)
  const initialized = ref(false)

  const isAuthenticated = computed(() => user.value !== null)

  async function login(username: string, password: string) {
    isLoading.value = true
    error.value = null
    try {
      const response = await authService.login(username, password)
      if (response.user) {
        user.value = response.user
      }
      return response
    } catch (err) {
      error.value = err instanceof Error ? err.message : 'Erreur de connexion'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  async function initializeAuth() {
    try {
      await fetchCurrentUser()
    } catch (err) {
      user.value = null
    } finally {
      initialized.value = true
    }
  }

  async function register(username: string, email: string, password: string) {
    isLoading.value = true
    error.value = null
    try {
      const response = await authService.register(username, email, password)
      return response
    } catch (err) {
      error.value = err instanceof Error ? err.message : 'Erreur d\'inscription'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  async function logout() {
    try {
      await authService.logout()
      user.value = null
      error.value = null
    } catch (err) {
      error.value = err instanceof Error ? err.message : 'Erreur de déconnexion'
      throw err
    }
  }

  async function fetchCurrentUser() {
    isLoading.value = true
    error.value = null
    try {
      const response = await authService.me()
      if (response.user) {
        user.value = response.user
      }
      return response
    } catch (err) {
      const status = (err as any)?.response?.status
      // Si le token est expiré ou absent, on reste simplement déconnecté
      if (status === 401 || status === 403) {
        user.value = null
        return null
      }
      error.value = err instanceof Error ? err.message : 'Erreur lors de la récupération de l\'utilisateur'
      user.value = null
      return null
    } finally {
      isLoading.value = false
    }
  }

  function clearError() {
    error.value = null
  }

  return {
    user,
    isLoading,
    error,
    isAuthenticated,
    login,
    register,
    logout,
    fetchCurrentUser,
    clearError,
    initialized,
    initializeAuth,
  }
})
