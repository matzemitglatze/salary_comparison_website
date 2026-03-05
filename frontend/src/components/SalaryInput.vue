<template>
  <div class="max-w-md mx-auto">
    <label class="block text-base font-semibold text-gray-700 dark:text-gray-300 mb-3">
      {{ label }}
    </label>
    <div class="relative">
      <span class="absolute inset-y-0 left-0 pl-4 flex items-center text-gray-500 dark:text-gray-400 text-lg font-semibold">
        €
      </span>
      <input
        :value="modelValue"
        @input="$emit('update:modelValue', ($event.target as HTMLInputElement).valueAsNumber || null)"
        type="number"
        step="1000"
        min="0"
        class="w-full pl-10 pr-4 py-3 text-lg border-2 border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-gray-100 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
        :placeholder="placeholder"
      />
    </div>
    <p class="mt-2 text-xs text-gray-500 dark:text-gray-400 text-center">
      {{ helpText }}
    </p>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  modelValue: number | null
  label: string
  placeholder?: string
  helpText?: string
}>()

defineEmits<{
  'update:modelValue': [value: number | null]
}>()
</script>
