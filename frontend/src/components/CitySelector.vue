<template>
  <div class="city-selector">
    <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
      {{ label }}
    </label>
    <div class="relative">
      <input
        v-model="searchQuery"
        @input="handleSearch"
        @focus="showDropdown = true"
        @blur="handleBlur"
        type="text"
        :placeholder="placeholder"
        class="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-gray-100 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
      />
      
      <!-- Dropdown with cities -->
      <div
        v-if="showDropdown && (filteredCities.length > 0 || isLoading)"
        class="absolute z-10 w-full mt-1 bg-white dark:bg-gray-700 border border-gray-300 dark:border-gray-600 rounded-lg shadow-lg max-h-60 overflow-auto"
      >
        <!-- Loading state -->
        <div v-if="isLoading" class="p-3 text-center text-gray-500 dark:text-gray-400">
          {{ $t('app.loading') }}
        </div>
        
        <!-- No results -->
        <div v-else-if="filteredCities.length === 0 && searchQuery" class="p-3 text-center text-gray-500 dark:text-gray-400">
          {{ $t('cities.selector.noResults') }}
        </div>
        
        <!-- City list -->
        <div v-else>
          <button
            v-for="city in filteredCities"
            :key="city.id"
            @mousedown.prevent="selectCity(city)"
            class="w-full text-left p-3 hover:bg-gray-100 dark:hover:bg-gray-600 border-b border-gray-100 dark:border-gray-600 last:border-b-0 transition-colors"
          >
            <div class="font-medium text-gray-900 dark:text-gray-100">{{ city.name }}</div>
            <div class="text-sm text-gray-500 dark:text-gray-400">{{ city.country }}</div>
          </button>
        </div>
      </div>
    </div>

    <!-- Error message -->
    <div v-if="error" class="mt-2 text-sm text-red-600 dark:text-red-400">
      {{ error }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { citiesApi } from '@/api'
import type { City } from '@/types/api'

const { t, locale } = useI18n()

interface Props {
  label: string
  placeholder?: string
  multiple?: boolean
  maxSelections?: number
  modelValue?: City | City[]
  excludedCityId?: number | null
}

interface Emits {
  (e: 'update:modelValue', value: City | City[]): void
  (e: 'change', value: City | City[]): void
}

const props = withDefaults(defineProps<Props>(), {
  placeholder: 'Stadt suchen...',
  multiple: false,
  maxSelections: 4
})

const emit = defineEmits<Emits>()

const searchQuery = ref('')
const showDropdown = ref(false)
const isLoading = ref(false)
const error = ref('')
const allCities = ref<City[]>([])
const selectedCities = ref<City[]>([])

// Filter cities based on search query
const filteredCities = computed(() => {
  let cities = allCities.value
  
  // Exclude specific city if provided (e.g., base city in reverse mode)
  if (props.excludedCityId) {
    cities = cities.filter(city => city.id !== props.excludedCityId)
  }
  
  if (!searchQuery.value) return cities
  
  const query = searchQuery.value.toLowerCase()
  return cities.filter(city => 
    city.name.toLowerCase().includes(query) || 
    city.country.toLowerCase().includes(query)
  )
})

// Load cities on component mount
onMounted(async () => {
  await loadCities()
  
  // Initialize selected cities from modelValue
  if (props.modelValue) {
    if (props.multiple && Array.isArray(props.modelValue)) {
      selectedCities.value = [...props.modelValue]
    } else if (!props.multiple && !Array.isArray(props.modelValue)) {
      selectedCities.value = [props.modelValue]
      searchQuery.value = props.modelValue.name
    }
  }
})

// Watch for external changes to modelValue
watch(() => props.modelValue, (newValue) => {
  if (newValue) {
    if (props.multiple && Array.isArray(newValue)) {
      selectedCities.value = [...newValue]
    } else if (!props.multiple && !Array.isArray(newValue)) {
      selectedCities.value = [newValue]
      searchQuery.value = newValue.name
    }
  } else {
    selectedCities.value = []
    searchQuery.value = ''
  }
})

// Watch for language changes and reload cities
watch(locale, async (newLocale, oldLocale) => {
  if (newLocale !== oldLocale) {
    await loadCities()
  }
})

async function loadCities() {
  isLoading.value = true
  error.value = ''
  
  try {
    // Get current locale from i18n and pass to API
    const currentLocale = locale.value
    allCities.value = await citiesApi.getCities(currentLocale)
  } catch (err) {
    error.value = t('cities.selector.loadError')
  } finally {
    isLoading.value = false
  }
}

function handleSearch() {
  showDropdown.value = true
}

function handleBlur() {
  // Delay hiding dropdown to allow click events
  setTimeout(() => {
    showDropdown.value = false
  }, 200)
}

function selectCity(city: City) {
  if (props.multiple) {
    // Check if city is already selected
    if (selectedCities.value.find(c => c.id === city.id)) {
      return
    }
    
    // Allow up to 6 cities (warning will be shown in CompareView for >4)
    if (selectedCities.value.length >= 6) {
      return
    }
    
    selectedCities.value.push(city)
    searchQuery.value = ''
    emit('update:modelValue', [...selectedCities.value])
    emit('change', [...selectedCities.value])
  } else {
    selectedCities.value = [city]
    searchQuery.value = city.name
    showDropdown.value = false
    emit('update:modelValue', city)
    emit('change', city)
  }
}

function removeCity(cityId: number) {
  selectedCities.value = selectedCities.value.filter(c => c.id !== cityId)
  
  if (props.multiple) {
    emit('update:modelValue', [...selectedCities.value])
    emit('change', [...selectedCities.value])
  } else {
    searchQuery.value = ''
    emit('update:modelValue', undefined)
    emit('change', undefined)
  }
}
</script>

<style scoped>
.city-selector {
  position: relative;
}
</style>