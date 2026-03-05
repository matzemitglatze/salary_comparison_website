export interface City {
  id: number
  name: string
  country: string
  cost_of_living_index: number
  rent_index: number
  image: string | null
  latitude: number
  longitude: number
}

export interface CityDetail extends City {
  cost_of_living_plus_rent_index: number
  groceries_index: number
  restaurant_price_index: number
  local_purchasing_power_index: number
  average_tax_rate: number
  is_active: boolean
  created_at: string
  updated_at: string
  translations: CityTranslation[]
  salary_data: SalaryData[]
}

export interface CityTranslation {
  id: number
  language_code: string
  description: string
  highlights: string
}

export interface SalaryData {
  id: number
  job_title: string
  experience_level: string
  salary_min: number
  salary_max: number
  salary_avg: number
  currency: string
  source: string
  source_url: string | null
}

export interface ComparisonRequest {
  city_ids: number[]
  annual_salary?: number
}

export interface ComparisonResult {
  cities: CityComparison[]
  base_city_id: number
  summary: ComparisonSummary
}

export interface CityComparison {
  city: City
  cost_of_living_index: number
  rent_index: number
  combined_index: number
  gross_salary?: number
  net_salary?: number
  adjusted_salary?: number
  purchasing_power?: number
  required_salary?: number
  cost_difference_percent?: number
  purchasing_power_difference_percent?: number
}

export interface ComparisonSummary {
  total_cities: number
  base_city: string
  lowest_cost_city: string
  highest_cost_city: string
  best_purchasing_power_city?: string
  // Reverse mode specific fields
  lowest_salary_city?: string
  highest_salary_city?: string
  lowest_required_salary?: number
  highest_required_salary?: number
}

export interface Statistics {
  total_cities: number
  avg_cost_of_living_index: number
  avg_rent_index: number
  countries: string[]
  most_expensive_city: {
    name: string
    index: number
  }
  least_expensive_city: {
    name: string
    index: number
  }
}

export interface ApiResponse<T> {
  data: T
  status: number
  message?: string
}