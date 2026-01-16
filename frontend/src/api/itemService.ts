import api from './index'
import type { Item, CreateItemDto, UpdateItemDto } from '../types/item'

export const itemService = {
  async getByList(listId: string): Promise<Item[]> {
    const { data } = await api.get<Item[]>(`/api/lists/${listId}/items`)
    return data
  },

  async create(listId: string, payload: CreateItemDto): Promise<Item> {
    const { data } = await api.post<Item>(`/api/lists/${listId}/items`, payload)
    return data
  },

  async update(listId: string, itemId: string, payload: UpdateItemDto): Promise<Item> {
    const { data } = await api.put<Item>(`/api/lists/${listId}/items/${itemId}`, payload)
    return data
  },

  async remove(listId: string, itemId: string): Promise<void> {
    await api.delete(`/api/lists/${listId}/items/${itemId}`)
  },

  async markAsDone(listId: string, itemId: string, comment?: string): Promise<Item> {
    const { data } = await api.post<Item>(`/api/lists/${listId}/items/${itemId}/done`, { comment })
    return data
  },

  async undoDone(listId: string, itemId: string): Promise<Item> {
    const { data } = await api.delete<Item>(`/api/lists/${listId}/items/${itemId}/done`)
    return data
  }
}

export default itemService
