<template>
  <div class="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6">
    <h2 class="text-2xl font-bold mb-4 text-gray-800 dark:text-gray-100">
      {{ $t('results.summary.title') }}
    </h2>
    
    <!-- Mode-specific explanation -->
    <div class="bg-gradient-to-r from-blue-50 to-indigo-50 dark:from-blue-900/30 dark:to-indigo-900/30 p-5 rounded-lg mb-4">
      <div class="flex items-start">
        <div class="flex-shrink-0">
          <svg class="h-6 w-6 text-blue-600 dark:text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
          </svg>
        </div>
        <div class="ml-3 flex-1">
          <h3 class="text-base font-semibold text-blue-900 dark:text-blue-100 mb-2">
            {{ isReverseMode ? $t('results.summary.reverse_explanation_title') : $t('results.summary.compare_explanation_title') }}
          </h3>
          <div class="text-sm text-blue-800 dark:text-blue-200 space-y-2">
            <p v-if="isReverseMode">
              {{ $t('results.summary.reverse_explanation_intro', { 
                salary: formattedSalary, 
                city: summary.base_city 
              }) }}
            </p>
            <p v-else>
              {{ $t('results.summary.compare_explanation_intro', { 
                salary: formattedSalary, 
                city: summary.base_city 
              }) }}
            </p>
            
            <!-- Reverse mode: Show salary range instead of cost details -->
            <template v-if="isReverseMode">
              <p v-if="summary.lowest_salary_city && summary.lowest_required_salary" class="font-medium text-green-700 dark:text-green-300">
                {{ $t('results.summary.lowest_salary_detail', {
                  city: summary.lowest_salary_city,
                  salary: formatCurrency(summary.lowest_required_salary)
                }) }}
              </p>
              
              <p v-if="summary.highest_salary_city && summary.highest_required_salary" class="font-medium text-orange-700 dark:text-orange-300">
                {{ $t('results.summary.highest_salary_detail', {
                  city: summary.highest_salary_city,
                  salary: formatCurrency(summary.highest_required_salary)
                }) }}
              </p>
            </template>
            
            <!-- Compare mode: Show cost and purchasing power details -->
            <template v-else>
              <p v-if="lowestCostCity" class="font-medium">
                {{ $t('results.summary.lowest_cost_detail', {
                  city: summary.lowest_cost_city,
                  index: lowestCostCity.combined_index.toFixed(1),
                  salary: formatCurrency(lowestCostCity.net_salary),
                  percent: formatPercent(lowestCostCity.cost_difference_percent)
                }) }}
              </p>
              
              <p v-if="highestCostCity" class="font-medium">
                {{ $t('results.summary.highest_cost_detail', {
                  city: summary.highest_cost_city,
                  index: highestCostCity.combined_index.toFixed(1),
                  salary: formatCurrency(highestCostCity.net_salary),
                  percent: formatPercent(highestCostCity.cost_difference_percent)
                }) }}
              </p>
              
              <p v-if="bestPowerCity && summary.best_purchasing_power_city" class="font-medium text-green-700 dark:text-green-300">
                {{ $t('results.summary.best_power_detail', {
                  city: summary.best_purchasing_power_city,
                  percent: formatPercent(bestPowerCity.purchasing_power_difference_percent)
                }) }}
              </p>
            </template>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Summary stats -->
    <div class="bg-gray-50 dark:bg-gray-700/50 p-4 rounded-lg">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
        <div>
          <span class="text-sm text-gray-600 dark:text-gray-400">{{ $t('results.summary.cities_compared') }}:</span>
          <span class="ml-2 font-semibold text-gray-900 dark:text-gray-100">{{ summary.total_cities }}</span>
        </div>
        <div>
          <span class="text-sm text-gray-600 dark:text-gray-400">{{ $t('results.summary.reference_city') }}:</span>
          <span class="ml-2 font-semibold text-gray-900 dark:text-gray-100">{{ summary.base_city }}</span>
        </div>
      </div>
      
      <!-- Compare mode: Show best purchasing power -->
      <div v-if="!isReverseMode && summary.best_purchasing_power_city" class="mt-3 pt-3 border-t border-gray-200 dark:border-gray-600">
        <span class="text-sm text-gray-600 dark:text-gray-400">{{ $t('results.summary.best_purchasing_power') }}:</span>
        <span class="ml-2 font-semibold text-green-600 dark:text-green-400">{{ summary.best_purchasing_power_city }}</span>
      </div>
      
      <!-- Reverse mode: Show salary range -->
      <template v-if="isReverseMode">
        <div v-if="summary.lowest_salary_city" class="mt-3 pt-3 border-t border-gray-200 dark:border-gray-600">
          <span class="text-sm text-gray-600 dark:text-gray-400">{{ $t('results.summary.lowest_salary_required') }}:</span>
          <span class="ml-2 font-semibold text-green-600 dark:text-green-400">{{ summary.lowest_salary_city }} ({{ formatCurrency(summary.lowest_required_salary) }})</span>
        </div>
        <div v-if="summary.highest_salary_city" class="mt-3 pt-3 border-t border-gray-200 dark:border-gray-600">
          <span class="text-sm text-gray-600 dark:text-gray-400">{{ $t('results.summary.highest_salary_required') }}:</span>
          <span class="ml-2 font-semibold text-orange-600 dark:text-orange-400">{{ summary.highest_salary_city }} ({{ formatCurrency(summary.highest_required_salary) }})</span>
        </div>
      </template>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { ComparisonSummary, CityComparison } from '@/types/api'

const props = defineProps<{
  summary: ComparisonSummary
  isReverseMode?: boolean
  salary: number | null
  cities: CityComparison[]
}>()

const formattedSalary = computed(() => {
  if (!props.salary) return '0 €'
  return props.salary.toLocaleString('de-DE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 })
})

const lowestCostCity = computed(() => props.cities.find(c => c.city.name === props.summary.lowest_cost_city))
const highestCostCity = computed(() => props.cities.find(c => c.city.name === props.summary.highest_cost_city))
const bestPowerCity = computed(() => props.cities.find(c => c.city.name === props.summary.best_purchasing_power_city))

const formatCurrency = (amount?: number | null) => {
  if (!amount) return '0 €'
  return amount.toLocaleString('de-DE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 })
}

const formatPercent = (value?: number | null) => {
  if (value === undefined || value === null) return '0%'
  const sign = value > 0 ? '+' : ''
  return `${sign}${value.toFixed(1)}%`
}
</script>
