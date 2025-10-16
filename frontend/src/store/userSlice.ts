import { createSlice, PayloadAction } from '@reduxjs/toolkit'

export type AuthState = {
  accessToken: string | null
  refreshToken: string | null
}

const initialState: AuthState = {
  accessToken: null,
  refreshToken: null,
}

const userSlice = createSlice({
  name: 'user',
  initialState,
  reducers: {
    setTokens(state, action: PayloadAction<AuthState>) {
      state.accessToken = action.payload.accessToken
      state.refreshToken = action.payload.refreshToken
    },
    logout(state) {
      state.accessToken = null
      state.refreshToken = null
    },
  },
})

export const { setTokens, logout } = userSlice.actions
export default userSlice.reducer


