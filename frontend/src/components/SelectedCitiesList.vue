<template>
  <div v-if="cities.length > 0" class="mb-4">
    <h3 class="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-3">
      {{ title }}
    </h3>
    <div class="flex flex-wrap gap-2">
      <div
        v-for="city in cities"
        :key="city.id"
        class="inline-flex items-center bg-blue-100 dark:bg-blue-900 text-blue-800 dark:text-blue-200 px-3 py-1 rounded-full text-sm font-medium"
      >
        <span>{{ city.name }}, {{ city.country }}</span>
        <button
          @click="$emit('remove', city)"
          class="ml-2 text-blue-600 dark:text-blue-400 hover:text-blue-800 dark:hover:text-blue-200 focus:outline-none"
          :title="removeTitle"
        >
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
          </svg>
        </button>
      </div>
    </div>
    
    <!-- Warning for too many cities -->
    <div v-if="showWarning" class="mt-3 p-3 bg-amber-50 dark:bg-amber-900/20 border border-amber-200 dark:border-amber-800 rounded-lg">
      <div class="flex items-center justify-center">
        <p class="text-sm text-amber-800 dark:text-amber-200">
          {{ warningMessage }}
        </p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { City } from '@/types/api'

defineProps<{
  cities: City[]
  title: string
  removeTitle: string
  showWarning?: boolean
  warningMessage?: string
}>()

defineEmits<{
  remove: [city: City]
}>()
</script>
