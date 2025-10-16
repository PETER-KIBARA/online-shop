import { createSlice, PayloadAction } from '@reduxjs/toolkit'

export type CartItem = {
  sku: number
  quantity: number
}

type CartState = {
  items: CartItem[]
}

const initialState: CartState = {
  items: [],
}

const cartSlice = createSlice({
  name: 'cart',
  initialState,
  reducers: {
    addItem(state, action: PayloadAction<CartItem>) {
      const existing = state.items.find(i => i.sku === action.payload.sku)
      if (existing) existing.quantity += action.payload.quantity
      else state.items.push(action.payload)
    },
    updateItem(state, action: PayloadAction<CartItem>) {
      const existing = state.items.find(i => i.sku === action.payload.sku)
      if (existing) existing.quantity = action.payload.quantity
    },
    clearCart(state) {
      state.items = []
    },
  },
})

export const { addItem, updateItem, clearCart } = cartSlice.actions
export default cartSlice.reducer


