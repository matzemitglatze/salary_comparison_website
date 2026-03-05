<template>
  <div class="compare-view pt-20 pb-8 bg-white dark:bg-gray-900">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 pt-8">
      <h1 class="text-3xl font-light text-center mb-8 text-gray-800 dark:text-gray-100">
        {{ $t('compare.title') }}
      </h1>

      <!-- Calculation Mode Toggle -->
      <CalculationModeSelector v-model="calculationMode" />

      <!-- Comparison Form -->
      <div class="bg-white dark:bg-gray-800 rounded-xl shadow-xl border border-gray-200 dark:border-gray-700 p-8 mb-8">
        <!-- Base City Selection -->
        <div class="mb-6">
          <div class="bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800 rounded-lg p-4 mb-4">
            <div class="flex items-start">
              <div class="flex-shrink-0">
                <svg class="h-5 w-5 text-blue-600 dark:text-blue-400 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd" />
                </svg>
              </div>
              <div class="ml-3">
                <p class="text-sm text-blue-800 dark:text-blue-200">
                  <strong>{{ $t('compare.howItWorks') }}:</strong> 
                  <span v-if="calculationMode === 'reverse'">
                    {{ $t('calculation_mode.reverse_description') }}
                  </span>
                  <span v-else>
                    {{ $t('calculation_mode.compare_description') }}
                  </span>
                </p>
              </div>
            </div>
          </div>
          <label class="block text-base font-semibold text-gray-700 dark:text-gray-300 mb-3">
            {{ calculationMode === 'reverse' ? $t('calculation_mode.base_city_label') : $t('compare.referenceCity') }}
          </label>
          <div class="max-w-md mx-auto">
            <CitySelector
              :label="calculationMode === 'reverse' ? $t('calculation_mode.base_city_placeholder') : $t('compare.referenceCitySelect')"
              :placeholder="calculationMode === 'reverse' ? $t('calculation_mode.base_city_placeholder') : $t('compare.referenceCitySelect')"
              :multiple="false"
              v-model="baseCity"
            />
          </div>
          
          <!-- Salary Input -->
          <div class="mt-6">
            <SalaryInput
              v-model="annualSalary"
              :label="calculationMode === 'reverse' ? $t('calculation_mode.current_salary_label') : $t('salary.annual')"
              :placeholder="$t('salary.placeholder')"
              :help-text="$t('compare.salaryHelpText')"
            />
          </div>
        </div>

        <!-- Selected Cities Display (shown above selector) -->
        <SelectedCitiesList
          :cities="selectedCities"
          :title="calculationMode === 'reverse' ? $t('compare.selectedTargetCities') : $t('compare.selectedCities')"
          :remove-title="$t('cities.selected.remove')"
          :show-warning="selectedCities.length > maxCities"
          :warning-message="warningMessage"
          @remove="removeCity"
        />

        <!-- City Selection -->
        <div class="mb-6">
          <CitySelector
            :label="calculationMode === 'reverse' ? $t('calculation_mode.target_cities_label') : $t('compare.additionalCities')"
            :placeholder="calculationMode === 'reverse' ? $t('calculation_mode.target_cities_placeholder') : $t('compare.additionalCitiesSelect')"
            :multiple="true"
            :max-selections="maxCities"
            :excluded-city-id="baseCity?.id"
            v-model="selectedCities"
          />
        </div>

        <!-- Custom City Form -->
        <div class="mb-6">
          <CustomCityForm
            @add-base-city="handleAddCustomBaseCity"
            @add-target-city="handleAddCustomTargetCity"
          />
        </div>

        <!-- Action Buttons -->
        <div class="flex justify-center space-x-4">
          <button
            @click="calculateComparison"
            :disabled="!canCompare || isLoading"
            class="bg-blue-600 dark:bg-blue-700 text-white px-8 py-3 rounded-lg font-semibold hover:bg-blue-700 dark:hover:bg-blue-600 transition-colors shadow-lg disabled:opacity-50 disabled:cursor-not-allowed flex items-center"
          >
            <span v-if="isLoading" class="mr-2">
              <svg class="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
            </span>
            {{ isLoading ? $t('comparison.calculating') : $t('comparison.calculate') }}
          </button>
          
          <button
            v-if="showResults"
            @click="resetComparison"
            class="bg-gray-600 dark:bg-gray-700 text-white px-6 py-3 rounded-lg font-semibold hover:bg-gray-700 dark:hover:bg-gray-600 transition-colors"
          >
            {{ $t('comparison.newSearch') }}
          </button>
        </div>
        
        <!-- Error Message -->
        <div v-if="error" class="mt-4">
          <AlertMessage
            type="error"
            :title="$t('comparison.error')"
            :message="error"
            :actions="[getRetryAction()]"
            @dismiss="clearError"
          />
        </div>
      </div>

      <!-- Loading Overlay -->
      <LoadingSpinner
        :show="isLoading"
        :overlay="true"
        :message="$t('comparison.calculating')"
        size="lg"
      />

      <!-- Results Section -->
      <div v-if="showResults && comparisonResult" id="results-section" class="space-y-8">
        <!-- Summary -->
        <ComparisonSummary 
          :summary="comparisonResult.summary" 
          :is-reverse-mode="calculationMode === 'reverse'" 
          :salary="annualSalary || 0"
          :cities="comparisonResult.cities"
        />
        
        <!-- City Comparison Cards -->
        <div class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          <ComparisonResultCard
            v-for="cityData in comparisonResult.cities"
            :key="cityData.city.id"
            :city-data="cityData"
            :is-reference="cityData.city.id === comparisonResult.base_city_id"
            :is-reverse-mode="calculationMode === 'reverse'"
          />
        </div>
        
        <!-- Chart Visualization -->
        <ComparisonChart 
          :data="comparisonResult.cities" 
          :is-reverse-mode="calculationMode === 'reverse'"
        />
        
        <!-- Info Note -->
        <div class="bg-gray-50 dark:bg-gray-700 rounded-lg p-6 mt-8">
          <p class="text-center text-gray-700 dark:text-gray-300">
            💡 <strong>{{ $t('app.note') }}:</strong> {{ $t('results.disclaimer') }}
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import CitySelector from '@/components/CitySelector.vue'
import CalculationModeSelector from '@/components/CalculationModeSelector.vue'
import SalaryInput from '@/components/SalaryInput.vue'
import SelectedCitiesList from '@/components/SelectedCitiesList.vue'
import ComparisonSummary from '@/components/ComparisonSummary.vue'
import ComparisonResultCard from '@/components/ComparisonResultCard.vue'
import ComparisonChart from '@/components/ComparisonChart.vue'
import AlertMessage from '@/components/AlertMessage.vue'
import LoadingSpinner from '@/components/LoadingSpinner.vue'
import CustomCityForm from '@/components/CustomCityForm.vue'
import { comparisonApi } from '@/api'
import { useError } from '@/composables/useApi'
import type { City, ComparisonResult, CityComparison, ComparisonSummary as ComparisonSummaryType } from '@/types/api'

const { t } = useI18n()

// Form state
const selectedCities = ref<City[]>([])
const annualSalary = ref<number | null>(50000)
const calculationMode = ref<'compare' | 'reverse'>('reverse')
const baseCity = ref<City | null>(null)
const customCities = ref<City[]>([]) // Track custom cities for local calculation

// UI state
const isLoading = ref(false)
const { error, clearError, handleApiError } = useError()
const comparisonResult = ref<ComparisonResult | null>(null)

// Computed properties
const maxCities = computed(() => calculationMode.value === 'reverse' ? 3 : 4)

const warningMessage = computed(() => {
  return calculationMode.value === 'reverse' 
    ? t('cities.selector.maxSelectionsReverse') 
    : t('cities.selector.maxSelections', { max: 4 })
})

const canCompare = computed(() => {
  const hasMinCities = selectedCities.value.length >= 1 && selectedCities.value.length <= maxCities.value
  const hasBaseCity = baseCity.value !== null
  return hasMinCities && hasBaseCity
})

const showResults = computed(() => comparisonResult.value !== null)

// Check if any city is a custom city (negative ID)
const hasCustomCities = computed(() => {
  const baseCityIsCustom = baseCity.value && baseCity.value.id < 0
  const hasCustomTargetCities = selectedCities.value.some(city => city.id < 0)
  return baseCityIsCustom || hasCustomTargetCities
})

// Local calculation for custom cities
const calculateLocalComparison = (): ComparisonResult => {
  const allCities: City[] = []
  
  // Add base city first
  if (baseCity.value) {
    allCities.push(baseCity.value)
  }
  
  // Add selected cities
  selectedCities.value.forEach(city => {
    if (!allCities.find(c => c.id === city.id)) {
      allCities.push(city)
    }
  })
  
  const baseCityData = baseCity.value as City & { cost_of_living_plus_rent_index?: number; average_tax_rate?: number }
  const baseCostIndex = Number(baseCityData.cost_of_living_index) || 100
  const baseRentIndex = Number(baseCityData.rent_index) || 50
  const baseCombinedIndex = Number(baseCityData.cost_of_living_plus_rent_index) || 
    (baseCostIndex + baseRentIndex) / 2
  const baseTaxRate = (Number(baseCityData.average_tax_rate) || 40) / 100
  const salary = annualSalary.value || 50000
  
  // Calculate base city purchasing power
  const baseNetSalary = salary * (1 - baseTaxRate)
  const basePurchasingPower = baseNetSalary / (baseCostIndex / 100)
  
  const cityComparisons: CityComparison[] = allCities.map(city => {
    const cityData = city as City & { cost_of_living_plus_rent_index?: number; average_tax_rate?: number }
    const costIndex = Number(cityData.cost_of_living_index) || 100
    const rentIndex = Number(cityData.rent_index) || 50
    const taxRate = (Number(cityData.average_tax_rate) || 40) / 100
    const combinedIndex = Number(cityData.cost_of_living_plus_rent_index) || 
      (costIndex + rentIndex) / 2
    
    let grossSalary: number
    let netSalary: number
    let purchasingPower: number
    let requiredSalary: number | undefined
    
    if (calculationMode.value === 'reverse') {
      if (city.id === baseCity.value?.id) {
        // Base city
        grossSalary = salary
        netSalary = salary * (1 - taxRate)
        purchasingPower = basePurchasingPower
        requiredSalary = salary
      } else {
        // Calculate required salary to maintain same purchasing power
        const requiredNet = basePurchasingPower * (costIndex / 100)
        grossSalary = requiredNet / (1 - taxRate)
        netSalary = requiredNet
        purchasingPower = basePurchasingPower
        requiredSalary = grossSalary
      }
    } else {
      // Compare mode
      grossSalary = salary
      netSalary = salary * (1 - taxRate)
      purchasingPower = netSalary / (costIndex / 100)
    }
    
    const costDiffPercent = city.id !== baseCity.value?.id 
      ? ((combinedIndex - baseCombinedIndex) / baseCombinedIndex) * 100 
      : 0
    
    const ppDiffPercent = city.id !== baseCity.value?.id 
      ? ((purchasingPower - basePurchasingPower) / basePurchasingPower) * 100 
      : 0
    
    return {
      city: {
        id: city.id,
        name: city.name,
        country: city.country,
        cost_of_living_index: costIndex,
        rent_index: rentIndex,
        image: city.image,
        latitude: city.latitude,
        longitude: city.longitude
      },
      cost_of_living_index: costIndex,
      rent_index: rentIndex,
      combined_index: combinedIndex,
      gross_salary: grossSalary,
      net_salary: netSalary,
      adjusted_salary: purchasingPower,
      purchasing_power: purchasingPower,
      required_salary: requiredSalary,
      cost_difference_percent: costDiffPercent,
      purchasing_power_difference_percent: ppDiffPercent
    }
  })
  
  // Find cities for summary
  const lowestCostCity = [...cityComparisons].sort((a, b) => a.combined_index - b.combined_index)[0]
  const highestCostCity = [...cityComparisons].sort((a, b) => b.combined_index - a.combined_index)[0]
  
  const summary: ComparisonSummaryType = {
    total_cities: cityComparisons.length,
    base_city: baseCity.value?.name || '',
    lowest_cost_city: lowestCostCity.city.name,
    highest_cost_city: highestCostCity.city.name
  }
  
  if (calculationMode.value === 'reverse') {
    const lowestSalaryCity = [...cityComparisons].sort((a, b) => (a.required_salary || 0) - (b.required_salary || 0))[0]
    const highestSalaryCity = [...cityComparisons].sort((a, b) => (b.required_salary || 0) - (a.required_salary || 0))[0]
    summary.lowest_salary_city = lowestSalaryCity.city.name
    summary.highest_salary_city = highestSalaryCity.city.name
    summary.lowest_required_salary = lowestSalaryCity.required_salary
    summary.highest_required_salary = highestSalaryCity.required_salary
  } else {
    const bestPpCity = [...cityComparisons].sort((a, b) => (b.purchasing_power || 0) - (a.purchasing_power || 0))[0]
    summary.best_purchasing_power_city = bestPpCity.city.name
  }
  
  return {
    cities: cityComparisons,
    base_city_id: baseCity.value?.id || 0,
    summary
  }
}

const calculateComparison = async () => {
  if (!canCompare.value) {
    handleApiError({ message: t('cities.selector.minSelections') })
    return
  }

  clearError()
  
  try {
    isLoading.value = true
    
    // Check if we have custom cities - use local calculation
    if (hasCustomCities.value) {
      comparisonResult.value = calculateLocalComparison()
    } else {
      // Use API for database cities
      const cityIds = selectedCities.value.map(city => city.id)
      
      // Always include base city in the comparison
      if (baseCity.value && !cityIds.includes(baseCity.value.id)) {
        cityIds.unshift(baseCity.value.id)
      }
      
      const request = {
        city_ids: cityIds,
        annual_salary: annualSalary.value || undefined,
        calculation_mode: calculationMode.value,
        base_city_id: baseCity.value?.id
      }
      
      comparisonResult.value = await comparisonApi.compareCities(request)
    }
    
    // Scroll to results after successful calculation
    setTimeout(() => {
      const resultsElement = document.getElementById('results-section')
      if (resultsElement) {
        resultsElement.scrollIntoView({ behavior: 'smooth', block: 'start' })
      }
    }, 100)
  } catch (err) {
    handleApiError(err)
    comparisonResult.value = null
  } finally {
    isLoading.value = false
  }
}

const resetComparison = () => {
  comparisonResult.value = null
  clearError()
  // Scroll back to top
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Watch for calculation mode changes to reset form
watch(calculationMode, () => {
  comparisonResult.value = null
  baseCity.value = null
  customCities.value = []
  clearError()
})

// Watch for base city changes to remove it from selected cities if it was selected
watch(baseCity, (newBaseCity) => {
  if (newBaseCity) {
    // Remove base city from selected cities if it's there
    selectedCities.value = selectedCities.value.filter(city => city.id !== newBaseCity.id)
  }
})

// Remove city from selection
const removeCity = (cityToRemove: City) => {
  selectedCities.value = selectedCities.value.filter(city => city.id !== cityToRemove.id)
  // Also remove from custom cities if it's a custom city
  customCities.value = customCities.value.filter(city => city.id !== cityToRemove.id)
  // Clear results if we have less than 2 cities
  if (selectedCities.value.length < 2) {
    comparisonResult.value = null
    clearError()
  }
}

// Handle adding custom city as base city
const handleAddCustomBaseCity = (city: City) => {
  baseCity.value = city
  customCities.value.push(city)
}

// Handle adding custom city as target city
const handleAddCustomTargetCity = (city: City) => {
  if (selectedCities.value.length < maxCities.value) {
    selectedCities.value.push(city)
    customCities.value.push(city)
  }
}

// Helper function to get error retry action
const getRetryAction = () => ({
  label: t('app.retry'),
  handler: calculateComparison
})
</script>

<style scoped>
.compare-view {
  min-height: 600px;
}
</style>
