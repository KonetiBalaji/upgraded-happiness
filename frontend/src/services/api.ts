/**
 * API Service Configuration
 * 
 * Configures Axios instance for making HTTP requests to the backend API.
 * Includes automatic token attachment and token refresh on 401 errors.
 */

import axios from 'axios'

// Create Axios instance with base configuration
const api = axios.create({
  baseURL: '/api/v1', // API base URL (relative, will use proxy in development)
  headers: {
    'Content-Type': 'application/json',
  },
})

// Add authentication token to requests if available
// This ensures all API requests include the JWT token in the Authorization header
const token = localStorage.getItem('token')
if (token) {
  api.defaults.headers.common['Authorization'] = `Bearer ${token}`
}

/**
 * Response interceptor for automatic token refresh
 * 
 * When a request returns 401 (Unauthorized), this interceptor attempts to
 * refresh the access token using the refresh token. If successful, it retries
 * the original request. If refresh fails, it redirects to login.
 */
api.interceptors.response.use(
  (response) => response, // Pass through successful responses
  async (error) => {
    // Handle 401 Unauthorized errors
    if (error.response?.status === 401) {
      const refreshToken = localStorage.getItem('refresh_token')
      if (refreshToken) {
        try {
          // Attempt to refresh the access token
          const response = await axios.post('/api/v1/auth/refresh', { refresh_token: refreshToken })
          const { access_token } = response.data
          
          // Store new token and update authorization header
          localStorage.setItem('token', access_token)
          api.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
          
          // Retry the original request with new token
          return api.request(error.config)
        } catch (refreshError) {
          // Refresh failed - clear tokens and redirect to login
          localStorage.removeItem('token')
          localStorage.removeItem('refresh_token')
          window.location.href = '/login'
        }
      } else {
        // No refresh token available - redirect to login
        window.location.href = '/login'
      }
    }
    return Promise.reject(error)
  }
)

export default api

