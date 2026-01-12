import axios, { AxiosInstance } from 'axios'

const api: AxiosInstance = axios.create({
  baseURL: (import.meta.env.VITE_BACKEND_URL) as string || 'http://localhost:5001',
  headers: {
    'Content-Type': 'application/json',
  },
  withCredentials: true,
})

export function setAuthToken(token: string | null) {
  if (token) api.defaults.headers.common['Authorization'] = `Bearer ${token}`
  else delete api.defaults.headers.common['Authorization']
}

// // Try to restore token from localStorage on load (optional)
// try {
//   const savedToken = localStorage.getItem('token')
//   if (savedToken) setAuthToken(savedToken)
// } catch (e) {
//   // ignore (e.g., during SSR)
// }
let isRefreshing = false
let failedQueue: any[] = []

const processQueue = (error: any, token: string | null = null) => {
  failedQueue.forEach(prom => {
    if (error) {
      prom.reject(error)
    } else {
      prom.resolve(token)
    }
  })
  failedQueue = []
}

// Simple response interceptor to centralize error handling
api.interceptors.response.use(
  response => response,
  async error => {
    const originalRequest = error.config

    // Si 401 et pas déjà tenté de refresh
    if (error?.response?.status === 401 && !originalRequest._retry) {
      if (isRefreshing) {
        // Mettre en file d'attente
        return new Promise((resolve, reject) => {
          failedQueue.push({ resolve, reject })
        }).then(() => {
          return api(originalRequest)
        }).catch(err => {
          return Promise.reject(err)
        })
      }

      originalRequest._retry = true
      isRefreshing = true

      try {
        // Appel au refresh endpoint
        await api.post('/auth/refresh')
        processQueue(null)
        return api(originalRequest)
      } catch (refreshError) {
        processQueue(refreshError, null)
        // Rediriger vers login ou déconnecter
        localStorage.removeItem('token')
        window.location.href = '/login'
        return Promise.reject(refreshError)
      } finally {
        isRefreshing = false
      }
    }

    return Promise.reject(error)
  }
)

export default api
