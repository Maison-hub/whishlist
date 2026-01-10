export interface Item {
  id: string
  name: string
  price?: string
  picture?: string
  listId: string
  description?: string
  isDone: boolean
  createdAt?: string
}

export interface CreateItemDto {
  name: string
  price?: string
  picture?: string
  description?: string
}

export interface UpdateItemDto extends Partial<CreateItemDto> {}
