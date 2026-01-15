import api, { setAuthToken } from './index'

interface AuthResponse {
  msg: string
  user?: {
    id: number
    username: string
    email?: string
  }
  access_token?: string
}

export const authService = {
  async login(username: string, password: string) {
    const { data } = await api.post<AuthResponse>('/auth/login', { username, password })
    if (data.access_token) setAuthToken(data.access_token) // DEPRECATED: now using httpOnly cookies
    return data
  },

  async register(username: string, email: string, password: string) {
    const { data } = await api.post<AuthResponse>('/auth/register', { username, email, password })
    return data
  },

  async logout() {
    await api.post('/auth/logout')
    setAuthToken(null)
  },

  async me() {
    const { data } = await api.get('/auth/me')
    return data
  },
}

export default authService
