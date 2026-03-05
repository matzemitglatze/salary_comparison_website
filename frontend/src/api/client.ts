import axios from 'axios'
import { getCurrentLocale } from '@/i18n'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8002/api'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor for debugging and adding language header
apiClient.interceptors.request.use(
  (config) => {
    // Add current language to Accept-Language header
    const currentLocale = getCurrentLocale()
    config.headers['Accept-Language'] = currentLocale
    
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    return Promise.reject(error)
  }
)

export default apiClient