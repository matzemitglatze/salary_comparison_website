<template>
  <div 
    class="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6"
    :class="{
      'ring-2 ring-blue-500': isReference,
      'border border-gray-200 dark:border-gray-700': !isReference
    }"
  >
    <div class="flex items-center justify-between mb-4">
      <h3 class="text-xl font-semibold text-gray-900 dark:text-gray-100">
        {{ cityData.city.name }}
      </h3>
      <span v-if="isReference" class="text-xs bg-blue-100 dark:bg-blue-900 text-blue-800 dark:text-blue-200 px-2 py-1 rounded-full">
        {{ $t('results.reference') }}
      </span>
    </div>
    
    <div class="text-sm text-gray-600 dark:text-gray-400 mb-4">
      {{ cityData.city.country }}
    </div>
    
    <!-- Cost of Living Info -->
    <div class="space-y-3">
      <div>
        <div class="flex justify-between items-center">
          <span class="text-sm text-gray-700 dark:text-gray-300">{{ $t('results.cost_index') }}</span>
          <span class="font-semibold text-gray-900 dark:text-gray-100">
            {{ costOfLivingIndex.toFixed(1) }}
          </span>
        </div>
        <div v-if="cityData.cost_difference_percent" class="text-xs" :class="{
          'text-green-600 dark:text-green-400': costDifferencePercent < 0,
          'text-red-600 dark:text-red-400': costDifferencePercent > 0,
          'text-gray-500 dark:text-gray-500': costDifferencePercent === 0
        }">
          {{ costDifferencePercent > 0 ? '+' : '' }}{{ costDifferencePercent.toFixed(1) }}% {{ $t('results.difference') }}
        </div>
      </div>
      
      <div>
        <div class="flex justify-between items-center">
          <span class="text-sm text-gray-700 dark:text-gray-300">{{ $t('results.rent_index') }}</span>
          <span class="font-semibold text-gray-900 dark:text-gray-100">
            {{ rentIndex.toFixed(1) }}
          </span>
        </div>
      </div>
      
      <!-- Salary Info -->
      <div v-if="cityData.purchasing_power" class="pt-3 border-t border-gray-200 dark:border-gray-600">
        <!-- Required Salary for Reverse Mode -->
        <div v-if="isReverseMode && cityData.required_salary" class="space-y-2">
          <div class="bg-gradient-to-r from-blue-50 to-indigo-50 dark:from-blue-900/30 dark:to-indigo-900/30 p-3 rounded-lg">
            <div class="text-xs font-medium text-gray-600 dark:text-gray-400 mb-1">
              {{ $t('calculation_mode.required_salary') }}
            </div>
            <div class="text-2xl font-bold text-blue-600 dark:text-blue-400">
              {{ cityData.required_salary.toLocaleString('de-DE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 }) }}
            </div>
            <div class="text-xs text-gray-500 dark:text-gray-400 mt-1">
              {{ $t('calculation_mode.salary_explanation') }}
            </div>
          </div>
          <div class="text-xs text-gray-500 dark:text-gray-400">
            {{ $t('salary.net') }}: {{ cityData.net_salary?.toLocaleString('de-DE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 }) }}
          </div>
        </div>
        
        <!-- Purchasing Power for Compare Mode -->
        <div v-else class="flex justify-between items-center mb-2">
          <span class="text-sm text-gray-700 dark:text-gray-300">{{ $t('salary.purchasing_power') }}</span>
          <span class="font-bold text-lg" :class="{
            'text-green-600 dark:text-green-400': cityData.purchasing_power_difference_percent && cityData.purchasing_power_difference_percent > 0,
            'text-red-600 dark:text-red-400': cityData.purchasing_power_difference_percent && cityData.purchasing_power_difference_percent < 0,
            'text-blue-600 dark:text-blue-400': !cityData.purchasing_power_difference_percent
          }">
            {{ cityData.purchasing_power.toLocaleString('de-DE', { style: 'currency', currency: 'EUR' }) }}
          </span>
        </div>
        <div v-if="cityData.purchasing_power_difference_percent" class="text-xs" :class="{
          'text-green-600 dark:text-green-400': purchasingPowerDiffPercent > 0,
          'text-red-600 dark:text-red-400': purchasingPowerDiffPercent < 0
        }">
          {{ purchasingPowerDiffPercent > 0 ? '+' : '' }}{{ purchasingPowerDiffPercent.toFixed(1) }}% {{ $t('results.difference') }}
        </div>
        <div v-if="cityData.net_salary && !isReverseMode" class="text-xs text-gray-500 dark:text-gray-400 mt-1">
          {{ $t('salary.net') }}: {{ cityData.net_salary.toLocaleString('de-DE', { style: 'currency', currency: 'EUR' }) }}
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { CityComparison } from '@/types/api'

const props = defineProps<{
  cityData: CityComparison
  isReference: boolean
  isReverseMode: boolean
}>()

// Helper functions to safely format numbers
const costOfLivingIndex = computed(() => Number(props.cityData.cost_of_living_index) || 0)
const rentIndex = computed(() => Number(props.cityData.rent_index) || 0)
const costDifferencePercent = computed(() => Number(props.cityData.cost_difference_percent) || 0)
const purchasingPowerDiffPercent = computed(() => Number(props.cityData.purchasing_power_difference_percent) || 0)
</script>
