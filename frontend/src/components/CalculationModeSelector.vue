<template>
  <div class="bg-transparent p-2 mb-8">
    <div class="max-w-4xl mx-auto">
      <!-- Header Image -->
      <div class="my-2 lg:my-6 rounded-lg overflow-hidden">
        <img 
          src="/media/salary_comparison_top_image.png" 
          alt="Salary Comparison"
          style="height: 300px; width: auto; object-fit: contain; display: block; margin: 0 auto;"
        />
      </div>
      <div class="grid md:grid-cols-2 gap-6">
        <!-- Reverse Mode Card (Benötigtes Gehalt ermitteln) - Links -->
        <label class="cursor-pointer group">
          <input
            :checked="modelValue === 'reverse'"
            @change="$emit('update:modelValue', 'reverse')"
            type="radio"
            value="reverse"
            class="sr-only"
          />
          <div class="relative p-6 border-2 rounded-xl transition-all duration-300 h-full shadow-lg hover:shadow-xl"
               :class="{
                 'border-blue-500 bg-gradient-to-br from-blue-50 to-blue-100 dark:from-blue-900/30 dark:to-blue-800/20 shadow-blue-200 dark:shadow-blue-900/50': modelValue === 'reverse',
                 'border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-700/50 hover:border-blue-300 dark:hover:border-blue-600 hover:bg-gradient-to-br hover:from-blue-50 hover:to-blue-100 dark:hover:from-blue-900/20 dark:hover:to-blue-800/10': modelValue !== 'reverse'
               }">
            <div class="flex items-start">
              <div class="flex-shrink-0">
                <!-- Custom Radio Button -->
                <div class="w-6 h-6 border-2 rounded-full transition-all duration-300 relative"
                     :class="{
                       'border-blue-500 bg-blue-500 shadow-md': modelValue === 'reverse',
                       'border-gray-300 dark:border-gray-500 bg-white dark:bg-gray-600 group-hover:border-blue-400': modelValue !== 'reverse'
                     }">
                  <div v-if="modelValue === 'reverse'" class="absolute inset-1 bg-white rounded-full animate-pulse"></div>
                </div>
              </div>
              <div class="ml-4 flex-1">
                <!-- Icon + Title -->
                <div class="flex items-center mb-2">
                  <div class="text-lg font-bold transition-colors"
                       :class="{
                         'text-blue-700 dark:text-blue-300': modelValue === 'reverse',
                         'text-gray-800 dark:text-gray-200 group-hover:text-blue-600 dark:group-hover:text-blue-400': modelValue !== 'reverse'
                       }">
                    {{ $t('calculation_mode.reverse') }}
                  </div>
                </div>
                <p class="text-sm leading-relaxed transition-colors"
                   :class="{
                     'text-blue-600 dark:text-blue-300': modelValue === 'reverse',
                     'text-gray-600 dark:text-gray-400 group-hover:text-blue-500 dark:group-hover:text-blue-400': modelValue !== 'reverse'
                   }">
                  {{ $t('calculation_mode.reverse_short') }}
                </p>
              </div>
            </div>
          </div>
        </label>
        
        <!-- Compare Mode Card (Kaufkraft vergleichen) - Rechts -->
        <label class="cursor-pointer group">
          <input
            :checked="modelValue === 'compare'"
            @change="$emit('update:modelValue', 'compare')"
            type="radio"
            value="compare"
            class="sr-only"
          />
          <div class="relative p-6 border-2 rounded-xl transition-all duration-300 h-full shadow-lg hover:shadow-xl"
               :class="{
                 'border-blue-500 bg-gradient-to-br from-blue-50 to-blue-100 dark:from-blue-900/30 dark:to-blue-800/20 shadow-blue-200 dark:shadow-blue-900/50': modelValue === 'compare',
                 'border-gray-200 dark:border-gray-600 bg-gray-50 dark:bg-gray-700/50 hover:border-blue-300 dark:hover:border-blue-600 hover:bg-gradient-to-br hover:from-blue-50 hover:to-blue-100 dark:hover:from-blue-900/20 dark:hover:to-blue-800/10': modelValue !== 'compare'
               }">
            <div class="flex items-start">
              <div class="flex-shrink-0">
                <!-- Custom Radio Button -->
                <div class="w-6 h-6 border-2 rounded-full transition-all duration-300 relative"
                     :class="{
                       'border-blue-500 bg-blue-500 shadow-md': modelValue === 'compare',
                       'border-gray-300 dark:border-gray-500 bg-white dark:bg-gray-600 group-hover:border-blue-400': modelValue !== 'compare'
                     }">
                  <div v-if="modelValue === 'compare'" class="absolute inset-1 bg-white rounded-full animate-pulse"></div>
                </div>
              </div>
              <div class="ml-4 flex-1">
                <!-- Icon + Title -->
                <div class="flex items-center mb-2">
                  <div class="text-lg font-bold transition-colors"
                       :class="{
                         'text-blue-700 dark:text-blue-300': modelValue === 'compare',
                         'text-gray-800 dark:text-gray-200 group-hover:text-blue-600 dark:group-hover:text-blue-400': modelValue !== 'compare'
                       }">
                    {{ $t('calculation_mode.compare') }}
                  </div>
                </div>
                <p class="text-sm leading-relaxed transition-colors"
                   :class="{
                     'text-blue-600 dark:text-blue-300': modelValue === 'compare',
                     'text-gray-600 dark:text-gray-400 group-hover:text-blue-500 dark:group-hover:text-blue-400': modelValue !== 'compare'
                   }">
                  {{ $t('calculation_mode.compare_short') }}
                </p>
              </div>
            </div>
          </div>
        </label>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  modelValue: 'compare' | 'reverse'
}>()

defineEmits<{
  'update:modelValue': [value: 'compare' | 'reverse']
}>()
</script>
