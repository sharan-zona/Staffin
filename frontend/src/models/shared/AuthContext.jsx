
import { createContext, useContext, useState } from 'react'
import { login as loginService, logout as logoutService } from '../../services/authService'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [token, setToken] = useState(null)

  async function login(credentials) {
    const data = await loginService(credentials)

    setToken(data.session_token)
    setUser({
      role: credentials.role,
      identifier: credentials.identifier,
    })

    return data
  }

  async function logout() {
    if (token) {
      await logoutService(token)
    }

    setUser(null)
    setToken(null)
  }

  return (
    <AuthContext.Provider value={{ user, token, login, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  return useContext(AuthContext)
}
