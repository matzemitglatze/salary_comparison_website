<template>
  <div class="custom-city-form">
    <!-- Collapsible Header -->
    <button
      @click="isExpanded = !isExpanded"
      class="w-full flex items-center justify-between p-4 bg-gray-100 dark:bg-gray-700 rounded-lg hover:bg-gray-200 dark:hover:bg-gray-600 transition-colors"
    >
      <div class="flex items-center">
        <svg class="w-5 h-5 mr-2 text-blue-600 dark:text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
        </svg>
        <span class="font-medium text-gray-700 dark:text-gray-200">
          {{ $t('custom_city.title') }}
        </span>
      </div>
      <svg 
        class="w-5 h-5 text-gray-500 dark:text-gray-400 transition-transform duration-200"
        :class="{ 'rotate-180': isExpanded }"
        fill="none" stroke="currentColor" viewBox="0 0 24 24"
      >
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
      </svg>
    </button>

    <!-- Collapsible Content -->
    <transition name="collapse">
      <div v-if="isExpanded" class="mt-4 p-4 bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 rounded-lg">
        <p class="text-sm text-gray-600 dark:text-gray-400 mb-4">
          {{ $t('custom_city.description') }}
        </p>
        
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- City Name -->
          <div>
            <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              {{ $t('custom_city.name') }} *
            </label>
            <input
              v-model="form.name"
              type="text"
              :placeholder="$t('custom_city.name_placeholder')"
              class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-700 dark:text-white"
            />
          </div>

          <!-- Country -->
          <div>
            <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              {{ $t('custom_city.country') }} *
            </label>
            <input
              v-model="form.country"
              type="text"
              :placeholder="$t('custom_city.country_placeholder')"
              class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-700 dark:text-white"
            />
          </div>

          <!-- Cost of Living Index -->
          <div>
            <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              {{ $t('custom_city.cost_of_living_index') }} *
              <span class="text-gray-500 font-normal">({{ $t('custom_city.index_hint') }})</span>
            </label>
            <input
              v-model.number="form.cost_of_living_index"
              type="number"
              step="0.1"
              min="0"
              placeholder="z.B. 75.0"
              class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-700 dark:text-white"
            />
          </div>

          <!-- Rent Index -->
          <div>
            <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              {{ $t('custom_city.rent_index') }} *
              <span class="text-gray-500 font-normal">({{ $t('custom_city.index_hint') }})</span>
            </label>
            <input
              v-model.number="form.rent_index"
              type="number"
              step="0.1"
              min="0"
              placeholder="z.B. 45.0"
              class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-700 dark:text-white"
            />
          </div>

          <!-- Average Tax Rate -->
          <div>
            <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              {{ $t('custom_city.tax_rate') }} *
              <span class="text-gray-500 font-normal">({{ $t('custom_city.tax_hint') }})</span>
            </label>
            <input
              v-model.number="form.average_tax_rate"
              type="number"
              step="0.1"
              min="0"
              max="100"
              placeholder="z.B. 42.0"
              class="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-700 dark:text-white"
            />
          </div>
        </div>

        <!-- Info Box -->
        <div class="mt-4 p-3 bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800 rounded-lg">
          <p class="text-xs text-blue-700 dark:text-blue-300">
            💡 {{ $t('custom_city.numbeo_hint') }}
            <a 
              href="https://www.numbeo.com/cost-of-living/" 
              target="_blank" 
              rel="noopener noreferrer"
              class="underline hover:text-blue-900 dark:hover:text-blue-100"
            >
              numbeo.com
            </a>
          </p>
        </div>

        <!-- Action Buttons -->
        <div class="mt-4 flex justify-end space-x-3">
          <button
            @click="resetForm"
            class="px-4 py-2 text-sm font-medium text-gray-700 dark:text-gray-300 bg-gray-100 dark:bg-gray-700 rounded-lg hover:bg-gray-200 dark:hover:bg-gray-600 transition-colors"
          >
            {{ $t('custom_city.reset') }}
          </button>
          <button
            @click="addCity('base')"
            :disabled="!isFormValid"
            class="px-4 py-2 text-sm font-medium text-white bg-green-600 rounded-lg hover:bg-green-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {{ $t('custom_city.add_as_base') }}
          </button>
          <button
            @click="addCity('target')"
            :disabled="!isFormValid"
            class="px-4 py-2 text-sm font-medium text-white bg-blue-600 rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {{ $t('custom_city.add_as_target') }}
          </button>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import type { City } from '@/types/api'

const emit = defineEmits<{
  (e: 'add-base-city', city: City): void
  (e: 'add-target-city', city: City): void
}>()

const isExpanded = ref(false)

// Generate a unique negative ID for custom cities (to distinguish from DB cities)
let customCityIdCounter = -1

const getNextCustomId = () => {
  return customCityIdCounter--
}

const form = ref({
  name: '',
  country: '',
  cost_of_living_index: null as number | null,
  rent_index: null as number | null,
  average_tax_rate: null as number | null
})

const isFormValid = computed(() => {
  return (
    form.value.name.trim() !== '' &&
    form.value.country.trim() !== '' &&
    form.value.cost_of_living_index !== null &&
    form.value.cost_of_living_index > 0 &&
    form.value.rent_index !== null &&
    form.value.rent_index > 0 &&
    form.value.average_tax_rate !== null &&
    form.value.average_tax_rate >= 0 &&
    form.value.average_tax_rate <= 100
  )
})

const createCityObject = (): City => {
  // Calculate combined index as average of cost_of_living and rent
  const costIndex = form.value.cost_of_living_index || 0
  const rentIndex = form.value.rent_index || 0
  const combinedIndex = (costIndex + rentIndex) / 2

  return {
    id: getNextCustomId(),
    name: form.value.name.trim(),
    country: form.value.country.trim(),
    cost_of_living_index: costIndex,
    rent_index: rentIndex,
    image: null,
    latitude: 0,
    longitude: 0,
    // Custom properties for comparison (will be used by backend simulation)
    cost_of_living_plus_rent_index: combinedIndex,
    average_tax_rate: form.value.average_tax_rate || 0,
    is_custom: true
  } as City & { cost_of_living_plus_rent_index: number; average_tax_rate: number; is_custom: boolean }
}

const addCity = (type: 'base' | 'target') => {
  if (!isFormValid.value) return
  
  const city = createCityObject()
  
  if (type === 'base') {
    emit('add-base-city', city)
  } else {
    emit('add-target-city', city)
  }
  
  // Reset form after adding
  resetForm()
}

const resetForm = () => {
  form.value = {
    name: '',
    country: '',
    cost_of_living_index: null,
    rent_index: null,
    average_tax_rate: null
  }
}
</script>

<style scoped>
.collapse-enter-active,
.collapse-leave-active {
  transition: all 0.3s ease;
  overflow: hidden;
}

.collapse-enter-from,
.collapse-leave-to {
  opacity: 0;
  max-height: 0;
  padding-top: 0;
  padding-bottom: 0;
  margin-top: 0;
}

.collapse-enter-to,
.collapse-leave-from {
  opacity: 1;
  max-height: 500px;
}
</style>
