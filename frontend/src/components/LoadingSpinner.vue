<template>
  <div v-if="show" :class="containerClasses">
    <!-- Overlay for full screen -->
    <div v-if="overlay" class="fixed inset-0 bg-gray-900 bg-opacity-50 z-50 flex items-center justify-center">
      <div class="bg-white dark:bg-gray-800 rounded-lg p-8 max-w-sm mx-4">
        <div class="flex flex-col items-center space-y-4">
          <!-- Spinner SVG -->
          <div :class="spinnerSizeClasses" class="animate-spin">
            <svg class="w-full h-full text-blue-600 dark:text-blue-400" fill="none" viewBox="0 0 24 24">
              <circle 
                class="opacity-25" 
                cx="12" 
                cy="12" 
                r="10" 
                stroke="currentColor" 
                stroke-width="4"
              ></circle>
              <path 
                class="opacity-75" 
                fill="currentColor" 
                d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
              ></path>
            </svg>
          </div>
          <p v-if="message" class="text-gray-700 dark:text-gray-300 text-center">{{ message }}</p>
        </div>
      </div>
    </div>
    
    <!-- Inline spinner -->
    <div v-else class="flex items-center justify-center space-x-3">
      <!-- Spinner SVG -->
      <div :class="spinnerSizeClasses" class="animate-spin">
        <svg class="w-full h-full text-blue-600 dark:text-blue-400" fill="none" viewBox="0 0 24 24">
          <circle 
            class="opacity-25" 
            cx="12" 
            cy="12" 
            r="10" 
            stroke="currentColor" 
            stroke-width="4"
          ></circle>
          <path 
            class="opacity-75" 
            fill="currentColor" 
            d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
          ></path>
        </svg>
      </div>
      <p v-if="message" class="text-gray-700 dark:text-gray-300">{{ message }}</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  show?: boolean
  message?: string
  size?: 'sm' | 'md' | 'lg' | 'xl'
  overlay?: boolean
  center?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  show: true,
  size: 'md',
  overlay: false,
  center: false
})

const spinnerSizeClasses = computed(() => {
  switch (props.size) {
    case 'sm':
      return 'w-4 h-4'
    case 'lg':
      return 'w-8 h-8'
    case 'xl':
      return 'w-12 h-12'
    default:
      return 'w-6 h-6'
  }
})

const containerClasses = computed(() => {
  if (props.overlay) {
    return ''
  }
  
  return props.center ? 'flex justify-center items-center py-8' : ''
})
</script>

<style scoped>
.animate-spin {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}
</style>