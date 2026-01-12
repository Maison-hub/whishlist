export interface Item {
  id: string
  name: string
  price?: string
  picture?: string
  listId: string
  description?: string
  isDone: boolean
  doneDescription?: string
  createdAt?: string
  doneUser?: doneUser
}

interface doneUser {
  id: number
  username: string
  email?: string
  picture?: string
}

export interface CreateItemDto {
  name: string
  price?: string
  picture?: string
  description?: string
}

export interface UpdateItemDto extends Partial<CreateItemDto> {}
