import apiClient from './client'
import type { 
  City, 
  CityDetail, 
  ComparisonRequest, 
  ComparisonResult, 
  Statistics,
  SalaryData 
} from '@/types/api'

export const citiesApi = {
  // Get list of all cities
  async getCities(language?: string): Promise<City[]> {
    let allCities: City[] = []
    let nextUrl = '/cities/'
    
    while (nextUrl) {
      const params: any = {}
      if (language) {
        params.lang = language  // Backend expects 'lang' not 'language'
      }
      
      const response = await apiClient.get(nextUrl, { params })
      const data = response.data
      allCities = allCities.concat(data.results || [])
      
      // Extract the path and query from the next URL, removing the /api/ prefix if present
      if (data.next) {
        const url = new URL(data.next)
        let path = url.pathname + url.search
        // Remove /api prefix if it exists since apiClient will add it
        if (path.startsWith('/api/')) {
          path = path.substring(4)
        }
        nextUrl = path
      } else {
        nextUrl = null
      }
    }
    
    return allCities
  },

  // Get detailed city information
  async getCityDetail(id: number): Promise<CityDetail> {
    const response = await apiClient.get(`/cities/${id}/`)
    return response.data
  },

  // Search cities by name or country
  async searchCities(query: string): Promise<City[]> {
    const response = await apiClient.get('/cities/', {
      params: { search: query }
    })
    return response.data.results || []
  },

  // Filter cities by country
  async getCitiesByCountry(country: string): Promise<City[]> {
    const response = await apiClient.get('/cities/', {
      params: { country }
    })
    return response.data
  }
}

export const comparisonApi = {
  // Compare cities
  async compareCities(request: ComparisonRequest): Promise<ComparisonResult> {
    const response = await apiClient.post('/comparison/compare/', request)
    return response.data
  },

  // Get global statistics
  async getStatistics(): Promise<Statistics> {
    const response = await apiClient.get('/comparison/statistics/')
    return response.data
  }
}

export const salaryApi = {
  // Get salary data for a city
  async getSalaryData(cityId?: number, jobTitle?: string, experienceLevel?: string): Promise<SalaryData[]> {
    const params: Record<string, any> = {}
    if (cityId) params.city = cityId
    if (jobTitle) params.job_title = jobTitle
    if (experienceLevel) params.experience_level = experienceLevel

    const response = await apiClient.get('/cities/salary-data/', { params })
    return response.data
  }
}

// Export all APIs
export { apiClient }
export * from '@/types/api'