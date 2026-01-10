import api from './index'

export interface PublicUser {
  id: number
  username: string
  email?: string
  picture?: string
}

export const userService = {
  async search(query: string): Promise<PublicUser[]> {
    const { data } = await api.get<PublicUser[]>(`/api/users/search`, { params: { q: query } })
    return data
  },

  async getSharedUsers(listId: string): Promise<Array<PublicUser & { shared_at?: string }>> {
    const { data } = await api.get(`/api/lists/${listId}/shared-with`)
    return data
  },

  async shareList(listId: string, userIds: number[]): Promise<{ shared: any[]; errors?: any[] }> {
    const { data } = await api.post(`/api/lists/${listId}/share`, { user_ids: userIds })
    return data
  },

  async unshare(listId: string, userId: number): Promise<void> {
    await api.delete(`/api/lists/${listId}/share/${userId}`)
  },
}

export default userService
