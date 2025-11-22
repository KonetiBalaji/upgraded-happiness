/**
 * Authentication Context
 * 
 * Provides authentication state and methods (login, register, logout) to the entire application.
 * Manages JWT token storage and user session state.
 */

import React, { createContext, useContext, useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../services/api'

// User interface - represents a user in the system
interface User {
  id: number
  email: string
  phone: string
  name: string
  role: string // 'seeker', 'helper', or 'both'
  languages_spoken: string[]
  points_balance: number
  trust_score: number
  verified: boolean
}

// Authentication context type - defines what the context provides
interface AuthContextType {
  user: User | null // Current authenticated user
  token: string | null // JWT access token
  login: (email: string, password: string) => Promise<void> // Login function
  register: (userData: RegisterData) => Promise<void> // Registration function
  logout: () => void // Logout function
  loading: boolean // Loading state during auth operations
}

// Registration data interface
interface RegisterData {
  email: string
  phone: string
  password: string
  name: string
  role: string
  languages_spoken: string[]
}

// Create the authentication context
const AuthContext = createContext<AuthContextType | undefined>(undefined)

/**
 * Authentication Provider Component
 * 
 * Wraps the application and provides authentication state and methods.
 * Manages user session, token storage, and API authentication headers.
 */
export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  // Authentication state
  const [user, setUser] = useState<User | null>(null) // Current user object
  const [token, setToken] = useState<string | null>(localStorage.getItem('token')) // JWT token from localStorage
  const [loading, setLoading] = useState(true) // Loading state for initial auth check

  // On mount, if token exists, fetch user information
  useEffect(() => {
    if (token) {
      // Set authorization header for API requests
      api.defaults.headers.common['Authorization'] = `Bearer ${token}`
      fetchUser()
    } else {
      setLoading(false)
    }
  }, [token])

  /**
   * Fetch current user information from API
   * Called on app load if token exists, or after successful login
   */
  const fetchUser = async () => {
    try {
      const response = await api.get('/auth/me')
      setUser(response.data)
    } catch (error) {
      // If token is invalid, clear it and log user out
      localStorage.removeItem('token')
      setToken(null)
    } finally {
      setLoading(false)
    }
  }

  /**
   * Login function - authenticates user and stores tokens
   * 
   * @param email - User's email address
   * @param password - User's password
   */
  const login = async (email: string, password: string) => {
    // OAuth2 password flow requires form data
    const formData = new FormData()
    formData.append('username', email) // OAuth2 uses 'username' field for email
    formData.append('password', password)

    const response = await api.post('/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    })

    // Store tokens in localStorage and state
    const { access_token, refresh_token } = response.data
    localStorage.setItem('token', access_token)
    localStorage.setItem('refresh_token', refresh_token)
    setToken(access_token)
    
    // Set authorization header for future API requests
    api.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
    
    // Fetch user information
    await fetchUser()
  }

  /**
   * Register function - creates a new user account
   * 
   * @param userData - User registration data
   */
  const register = async (userData: RegisterData) => {
    await api.post('/auth/register', userData)
  }

  /**
   * Logout function - clears authentication state and tokens
   */
  const logout = () => {
    // Clear tokens from localStorage
    localStorage.removeItem('token')
    localStorage.removeItem('refresh_token')
    
    // Clear state
    setToken(null)
    setUser(null)
    
    // Remove authorization header
    delete api.defaults.headers.common['Authorization']
  }

  return (
    <AuthContext.Provider value={{ user, token, login, register, logout, loading }}>
      {children}
    </AuthContext.Provider>
  )
}

/**
 * Custom hook to access authentication context
 * 
 * @returns AuthContextType - Authentication state and methods
 * @throws Error if used outside AuthProvider
 */
export const useAuth = () => {
  const context = useContext(AuthContext)
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}

