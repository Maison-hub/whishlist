export interface WishList {
  id: string
  name: string
  picture?: string
  description?: string
  userId?: number
  createdAt?: string
  isOwner?: boolean
}

export interface CreateListDto {
  name: string
  picture?: string
  description?: string
}
