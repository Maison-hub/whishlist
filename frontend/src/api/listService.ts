import api from './index'
import type { WishList, CreateListDto } from '../types/list'

export const listService = {
  async getAll(): Promise<{ owned_lists: WishList[]; shared_lists: WishList[] }> {
    const { data } = await api.get<{ owned_lists: WishList[]; shared_lists: WishList[] }>('/api/lists')
    return data
  },

  async getById(listId: string): Promise<WishList> {
    const { data } = await api.get<WishList>(`/api/lists/${listId}`)
    return data
  },

  async create(payload: CreateListDto): Promise<WishList> {
    const { data } = await api.post<WishList>('/api/lists', payload)
    return data
  },

  async remove(listId: string): Promise<void> {
    await api.delete(`/api/lists/${listId}`)
  },

  async update(listId: string, payload: Partial<CreateListDto>): Promise<WishList> {
    const { data } = await api.put<WishList>(`/api/lists/${listId}`, payload)
    return data
  },
}

export default listService
