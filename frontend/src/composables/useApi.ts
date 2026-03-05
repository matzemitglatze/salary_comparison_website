import { ref } from 'vue'

export function useLoading() {
  const isLoading = ref(false)
  
  const withLoading = async <T>(asyncFn: () => Promise<T>): Promise<T | null> => {
    isLoading.value = true
    try {
      const result = await asyncFn()
      return result
    } catch (error) {
      console.error('Operation failed:', error)
      return null
    } finally {
      isLoading.value = false
    }
  }
  
  return {
    isLoading: readonly(isLoading),
    withLoading
  }
}

export function useError() {
  const error = ref<string>('')
  
  const setError = (message: string) => {
    error.value = message
  }
  
  const clearError = () => {
    error.value = ''
  }
  
  const handleApiError = (err: any) => {
    if (err?.response?.data?.message) {
      setError(err.response.data.message)
    } else if (err?.response?.status === 404) {
      setError('Die angeforderte Ressource wurde nicht gefunden.')
    } else if (err?.response?.status === 500) {
      setError('Ein Serverfehler ist aufgetreten. Bitte versuchen Sie es später erneut.')
    } else if (err?.code === 'ECONNABORTED') {
      setError('Die Anfrage hat zu lange gedauert. Bitte überprüfen Sie Ihre Internetverbindung.')
    } else if (err?.message) {
      setError(err.message)
    } else {
      setError('Ein unerwarteter Fehler ist aufgetreten.')
    }
  }
  
  return {
    error: readonly(error),
    setError,
    clearError,
    handleApiError
  }
}

// Import readonly from vue
import { readonly } from 'vue'