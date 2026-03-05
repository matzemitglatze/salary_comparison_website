<template>
  <transition
    enter-active-class="transition ease-out duration-300"
    enter-from-class="opacity-0 transform scale-95"
    enter-to-class="opacity-100 transform scale-100"
    leave-active-class="transition ease-in duration-200"
    leave-from-class="opacity-100 transform scale-100"
    leave-to-class="opacity-0 transform scale-95"
  >
    <div
      v-if="show"
      :class="[
        'p-4 rounded-lg border flex items-start space-x-3',
        typeClasses
      ]"
    >
      <!-- Icon -->
      <div class="flex-shrink-0">
        <component :is="iconComponent" class="w-5 h-5" />
      </div>
      
      <!-- Content -->
      <div class="flex-1 min-w-0">
        <h3 v-if="title" class="text-sm font-medium mb-1">
          {{ title }}
        </h3>
        <p class="text-sm">
          {{ message }}
        </p>
        
        <!-- Action buttons -->
        <div v-if="actions.length > 0" class="mt-3 flex space-x-2">
          <button
            v-for="action in actions"
            :key="action.label"
            @click="action.handler"
            class="text-sm font-medium underline hover:no-underline focus:outline-none focus:ring-2 focus:ring-offset-2 rounded"
          >
            {{ action.label }}
          </button>
        </div>
      </div>
      
      <!-- Close button -->
      <div v-if="dismissible" class="flex-shrink-0">
        <button
          @click="$emit('dismiss')"
          class="inline-flex rounded-md p-1.5 focus:outline-none focus:ring-2 focus:ring-offset-2"
          :class="closeButtonClasses"
        >
          <span class="sr-only">{{ $t('app.close') }}</span>
          <XMarkIcon class="w-5 h-5" />
        </button>
      </div>
    </div>
  </transition>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'

const { t } = useI18n()

// Icons (simplified SVG components)
const CheckCircleIcon = {
  template: `
    <svg fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75L11.25 15 15 9.75M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
    </svg>
  `
}

const ExclamationTriangleIcon = {
  template: `
    <svg fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126zM12 15.75h.007v.008H12v-.008z" />
    </svg>
  `
}

const XCircleIcon = {
  template: `
    <svg fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" d="M9.75 9.75l4.5 4.5m0-4.5l-4.5 4.5M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
    </svg>
  `
}

const InformationCircleIcon = {
  template: `
    <svg fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" d="M11.25 11.25l.041-.02a.75.75 0 011.063.852l-.708 2.836a.75.75 0 001.063.853l.041-.021M21 12a9 9 0 11-18 0 9 9 0 0118 0zm-9-3.75h.008v.008H12V8.25z" />
    </svg>
  `
}

const XMarkIcon = {
  template: `
    <svg fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12" />
    </svg>
  `
}

interface Action {
  label: string
  handler: () => void
}

interface Props {
  type?: 'success' | 'warning' | 'error' | 'info'
  title?: string
  message: string
  show?: boolean
  dismissible?: boolean
  actions?: Action[]
}

interface Emits {
  (e: 'dismiss'): void
}

const props = withDefaults(defineProps<Props>(), {
  type: 'info',
  show: true,
  dismissible: true,
  actions: () => []
})

defineEmits<Emits>()

const iconComponent = computed(() => {
  switch (props.type) {
    case 'success':
      return CheckCircleIcon
    case 'warning':
      return ExclamationTriangleIcon
    case 'error':
      return XCircleIcon
    default:
      return InformationCircleIcon
  }
})

const typeClasses = computed(() => {
  switch (props.type) {
    case 'success':
      return 'bg-green-50 dark:bg-green-900 border-green-200 dark:border-green-700 text-green-800 dark:text-green-200'
    case 'warning':
      return 'bg-yellow-50 dark:bg-yellow-900 border-yellow-200 dark:border-yellow-700 text-yellow-800 dark:text-yellow-200'
    case 'error':
      return 'bg-red-50 dark:bg-red-900 border-red-200 dark:border-red-700 text-red-800 dark:text-red-200'
    default:
      return 'bg-blue-50 dark:bg-blue-900 border-blue-200 dark:border-blue-700 text-blue-800 dark:text-blue-200'
  }
})

const closeButtonClasses = computed(() => {
  switch (props.type) {
    case 'success':
      return 'text-green-400 hover:text-green-600 focus:ring-green-600 focus:ring-offset-green-50'
    case 'warning':
      return 'text-yellow-400 hover:text-yellow-600 focus:ring-yellow-600 focus:ring-offset-yellow-50'
    case 'error':
      return 'text-red-400 hover:text-red-600 focus:ring-red-600 focus:ring-offset-red-50'
    default:
      return 'text-blue-400 hover:text-blue-600 focus:ring-blue-600 focus:ring-offset-blue-50'
  }
})
</script>