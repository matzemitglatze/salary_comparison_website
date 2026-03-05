<template>
  <div class="comparison-chart bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6">
    <h3 class="text-xl font-semibold mb-4 text-gray-800 dark:text-gray-100">
      {{ chartTitle }}
    </h3>
    
    <!-- Chart Type Selector -->
    <div class="flex justify-center mb-6 space-x-2">
      <button
        v-for="type in chartTypes"
        :key="type.value"
        @click="activeChartType = type.value"
        :class="[
          'px-4 py-2 rounded-lg text-sm font-medium transition-colors',
          activeChartType === type.value
            ? 'bg-blue-600 text-white'
            : 'bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-300 dark:hover:bg-gray-600'
        ]"
      >
        {{ type.label }}
      </button>
    </div>

    <!-- Chart Canvas -->
    <div class="relative h-96">
      <canvas ref="chartCanvas" class="max-w-full h-full"></canvas>
    </div>
    
    <!-- Legend -->
    <div v-if="showLegend" class="mt-4 flex flex-wrap justify-center gap-4">
      <div
        v-for="(item, index) in legendItems"
        :key="index"
        class="flex items-center space-x-2"
      >
        <div
          class="w-4 h-4 rounded"
          :style="{ backgroundColor: item.color }"
        ></div>
        <span class="text-sm text-gray-700 dark:text-gray-300">{{ item.label }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch, computed, nextTick } from 'vue'
import { useI18n } from 'vue-i18n'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  RadialLinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  BarController,
  RadarController,
  Title,
  Tooltip,
  Legend,
  type ChartConfiguration,
  type ChartData,
  type ChartOptions,
  type Chart
} from 'chart.js'
import type { CityComparison } from '@/types/api'

// Register Chart.js components
ChartJS.register(
  CategoryScale,
  LinearScale,
  RadialLinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  BarController,
  RadarController,
  Title,
  Tooltip,
  Legend
)

interface Props {
  data: CityComparison[]
  title?: string
  showLegend?: boolean
  isReverseMode?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  title: '',
  showLegend: true,
  isReverseMode: false
})

const { t } = useI18n()
const chartTitle = computed(() => {
  if (props.title) return props.title
  return props.isReverseMode ? t('chart.comparison_title_reverse') : t('chart.comparison_title')
})

const chartCanvas = ref<HTMLCanvasElement>()
const chart = ref<Chart<'bar' | 'radar'> | null>(null)
const activeChartType = ref<'bar' | 'radar'>('bar')

const chartTypes = computed(() => [
  { value: 'bar' as const, label: t('chart.types.bar') },
  { value: 'radar' as const, label: t('chart.types.radar') }
])

// Color palette for cities
const colors = [
  '#3B82F6', // blue-500
  '#EF4444', // red-500
  '#10B981', // emerald-500
  '#F59E0B', // amber-500
  '#8B5CF6', // violet-500
  '#06B6D4', // cyan-500
  '#F97316', // orange-500
  '#84CC16'  // lime-500
]

// Computed legend items
const legendItems = computed(() => {
  if (!props.data?.length) return []
  
  if (activeChartType.value === 'radar') {
    // For radar chart, show cities
    return props.data.map((city, index) => ({
      label: city.city.name,
      color: colors[index % colors.length]
    }))
  } else {
    // For bar chart, show categories
    const categories = [
      { label: t('chart.categories.cost_of_living'), color: colors[0] },
      { label: t('chart.categories.rent'), color: colors[1] },
      { label: t('chart.categories.combined'), color: colors[2] }
    ]
    
    // In reverse mode, show required salary instead of purchasing power
    if (props.isReverseMode) {
      const hasRequiredSalary = props.data.some(city => city.required_salary)
      if (hasRequiredSalary) {
        categories.push({ label: t('chart.categories.required_salary'), color: colors[3] })
      }
    } else {
      // Add purchasing power if available
      const hasPurchasingPower = props.data.some(city => city.purchasing_power)
      if (hasPurchasingPower) {
        categories.push({ label: t('chart.categories.purchasing_power'), color: colors[3] })
      }
    }
    
    return categories
  }
})

// Chart data preparation
const prepareChartData = (): ChartData => {
  const labels = props.data.map(city => city.city.name)
  
  if (activeChartType.value === 'radar') {
    // For radar chart, show multiple metrics for each city
    return {
      labels: [t('chart.labels.cost_of_living'), t('chart.labels.rent'), t('chart.labels.combined'), t('chart.labels.purchasing_power')],
      datasets: props.data.map((city, index) => ({
        label: city.city.name,
        data: [
          Number(city.cost_of_living_index) || 0,
          Number(city.rent_index) || 0,
          Number(city.combined_index) || 0,
          Number(city.purchasing_power_difference_percent) || 0
        ],
        backgroundColor: colors[index % colors.length] + '20', // 20% opacity
        borderColor: colors[index % colors.length],
        borderWidth: 2,
        pointBackgroundColor: colors[index % colors.length],
        pointBorderColor: colors[index % colors.length],
      }))
    }
  } else {
    // For bar charts, show different metrics as separate datasets
    const datasets = []
    
    // Cost of Living Index
    datasets.push({
      label: t('chart.categories.cost_of_living'),
      data: props.data.map(city => Number(city.cost_of_living_index) || 0),
      backgroundColor: colors[0] + '80',
      borderColor: colors[0],
      borderWidth: 2,
      fill: false
    })
    
    // Rent Index
    datasets.push({
      label: t('chart.categories.rent'),
      data: props.data.map(city => Number(city.rent_index) || 0),
      backgroundColor: colors[1] + '80',
      borderColor: colors[1],
      borderWidth: 2,
      fill: false
    })
    
    // Combined Index
    datasets.push({
      label: t('chart.categories.combined'),
      data: props.data.map(city => Number(city.combined_index) || 0),
      backgroundColor: colors[2] + '80',
      borderColor: colors[2],
      borderWidth: 2,
      fill: false
    })
    
    // Purchasing Power (if available)
    const purchasingPowerData = props.data.map(city => 
      city.purchasing_power ? Number(city.purchasing_power) / 1000 : null
    )
    
    if (purchasingPowerData.some(val => val !== null)) {
      datasets.push({
        label: t('chart.categories.purchasing_power'),
        data: purchasingPowerData,
        backgroundColor: colors[3] + '80',
        borderColor: colors[3],
        borderWidth: 2,
        fill: false,
        yAxisID: 'y1'
      })
    }
    
    return {
      labels,
      datasets
    }
  }
}

// Chart options
const getChartOptions = (): ChartOptions => {
  const baseOptions: ChartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      title: {
        display: false
      },
      legend: {
        display: false // We use custom legend
      },
      tooltip: {
        mode: 'index',
        intersect: false,
        backgroundColor: 'rgba(0, 0, 0, 0.8)',
        titleColor: '#fff',
        bodyColor: '#fff',
        borderColor: '#374151',
        borderWidth: 1,
        callbacks: {
          label: function(context) {
            // Safely get label with fallback
            const datasetLabel = context?.dataset?.label
            let label = typeof datasetLabel === 'string' ? datasetLabel : ''
            
            if (label) {
              label += ': '
            }
            
            // Safely get value based on chart type
            const parsed = context?.parsed
            if (!parsed) return label
            
            let value = parsed.y !== null && parsed.y !== undefined 
              ? parsed.y 
              : parsed.r
              
            if (value !== null && value !== undefined && typeof value === 'number') {
              // Safe check for purchasing power dataset
              const labelLower = typeof datasetLabel === 'string' ? datasetLabel.toLowerCase() : ''
              const isPurchasingPower = labelLower.includes('purchasing power') ||
                                      labelLower.includes('kaufkraft') ||
                                      labelLower.includes('pouvoir') ||
                                      labelLower.includes('poder')
              
              if (isPurchasingPower) {
                try {
                  label += (value * 1000).toLocaleString('de-DE', { 
                    style: 'currency', 
                    currency: 'EUR' 
                  })
                } catch (e) {
                  label += (value * 1000).toFixed(0) + ' €'
                }
              } else {
                label += value.toFixed(1)
              }
            }
            return label
          }
        }
      }
    }
  }

  if (activeChartType.value === 'radar') {
    return {
      ...baseOptions,
      scales: {
        r: {
          beginAtZero: true,
          grid: {
            color: 'rgba(156, 163, 175, 0.2)'
          },
          angleLines: {
            color: 'rgba(156, 163, 175, 0.2)'
          },
          pointLabels: {
            color: '#6B7280',
            font: {
              size: 12
            }
          }
        }
      }
    }
  } else {
    return {
      ...baseOptions,
      scales: {
        x: {
          grid: {
            color: 'rgba(156, 163, 175, 0.2)'
          },
          ticks: {
            color: '#6B7280'
          }
        },
        y: {
          beginAtZero: true,
          grid: {
            color: 'rgba(156, 163, 175, 0.2)'
          },
          ticks: {
            color: '#6B7280'
          },
          title: {
            display: true,
            text: 'Index-Werte',
            color: '#6B7280'
          }
        },
        y1: {
          type: 'linear' as const,
          display: true,
          position: 'right' as const,
          grid: {
            drawOnChartArea: false,
          },
          ticks: {
            color: '#6B7280',
            callback: function(value) {
              return (value as number * 1000).toLocaleString('de-DE', { 
                style: 'currency', 
                currency: 'EUR' 
              })
            }
          },
          title: {
            display: true,
            text: 'Kaufkraft',
            color: '#6B7280'
          }
        }
      },
      interaction: {
        mode: 'index' as const,
        intersect: false,
      }
    }
  }
}

// Simple chart update function without recursion potential
const updateChart = () => {
  // Set lock to prevent concurrent execution
  if (isCreating) {
    return
  }
  isCreating = true

  try {
    // Validate input data first
    if (!props.data || !Array.isArray(props.data) || props.data.length === 0) {
      return
    }

    // Validate canvas
    const canvas = chartCanvas.value
    if (!canvas) {
      return
    }

    // Destroy existing chart if present
    if (chart.value) {
      chart.value.destroy()
      chart.value = null
    }

    // Get canvas context
    const ctx = canvas.getContext('2d')
    if (!ctx) {
      return
    }

    // Create chart data and options (without computed refs to prevent reactivity loops)
    // Determine the 4th metric based on mode
    const fourthMetricLabel = props.isReverseMode 
      ? t('chart.labels.required_salary')
      : t('chart.labels.purchasing_power')
    
    const fourthMetricData = props.isReverseMode
      ? props.data.map(city => city.required_salary ? Number(city.required_salary) / 1000 : 0)
      : props.data.map(city => city.purchasing_power ? Number(city.purchasing_power) / 1000 : 0)
    
    const fourthMetricCategoryLabel = props.isReverseMode 
      ? t('chart.categories.required_salary')
      : t('chart.categories.purchasing_power')
    
    const chartData = {
      labels: activeChartType.value === 'radar' 
        ? [t('chart.labels.cost_of_living'), t('chart.labels.rent'), t('chart.labels.combined'), fourthMetricLabel]
        : props.data.map(city => city.city.name),
      datasets: activeChartType.value === 'radar' 
        ? props.data.map((city, index) => ({
            label: city.city.name,
            data: [
              Number(city.cost_of_living_index) || 0,
              Number(city.rent_index) || 0,
              Number(city.combined_index) || 0,
              props.isReverseMode 
                ? (city.required_salary ? Number(city.required_salary) / 1000 : 0)
                : (Number(city.purchasing_power_difference_percent) || 0)
            ],
            backgroundColor: colors[index % colors.length] + '20',
            borderColor: colors[index % colors.length],
            borderWidth: 2,
            pointBackgroundColor: colors[index % colors.length],
            pointBorderColor: colors[index % colors.length],
          }))
        : [
            {
              label: t('chart.categories.cost_of_living'),
              data: props.data.map(city => Number(city.cost_of_living_index) || 0),
              backgroundColor: colors[0] + '80',
              borderColor: colors[0],
              borderWidth: 2,
            },
            {
              label: t('chart.categories.rent'),
              data: props.data.map(city => Number(city.rent_index) || 0),
              backgroundColor: colors[1] + '80',
              borderColor: colors[1],
              borderWidth: 2,
            },
            {
              label: t('chart.categories.combined'),
              data: props.data.map(city => Number(city.combined_index) || 0),
              backgroundColor: colors[2] + '80',
              borderColor: colors[2],
              borderWidth: 2,
            },
            {
              label: fourthMetricCategoryLabel,
              data: fourthMetricData,
              backgroundColor: colors[3] + '80',
              borderColor: colors[3],
              borderWidth: 2,
              yAxisID: 'y1'
            }
          ]
    }

    // Basic chart options without complex callbacks
    const y1AxisTitle = props.isReverseMode 
      ? t('chart.axis.required_salary')
      : t('chart.axis.purchasing_power')
    
    const chartOptions = {
      responsive: true,
      maintainAspectRatio: false,
      animation: false, // Disable animations completely to prevent issues
      plugins: {
        title: { display: false },
        legend: { display: false }
      },
      scales: activeChartType.value === 'radar' 
        ? { r: { beginAtZero: true } }
        : { 
            x: { beginAtZero: true }, 
            y: { 
              beginAtZero: true,
              title: {
                display: true,
                text: t('chart.axis.index_values')
              }
            },
            y1: {
              type: 'linear',
              display: true,
              position: 'right',
              beginAtZero: true,
              title: {
                display: true,
                text: y1AxisTitle
              },
              grid: {
                drawOnChartArea: false,
              }
            }
          }
    }

    // Create chart instance with proper typing
    const chartConfig: ChartConfiguration<'bar' | 'radar', number[], string> = {
      type: activeChartType.value,
      data: chartData,
      options: chartOptions as ChartOptions<'bar' | 'radar'>
    }
    
    chart.value = new ChartJS(ctx, chartConfig)

  } catch (error) {
    console.error('Chart creation error:', error)
    chart.value = null
  } finally {
    // Always release the lock
    isCreating = false
  }
}

// Simple watchers without recursion potential
let isCreating = false

// Watch for data changes with simple debounce
let dataWatchTimeout: NodeJS.Timeout | null = null
watch(() => props.data, () => {
  if (dataWatchTimeout) clearTimeout(dataWatchTimeout)
  dataWatchTimeout = setTimeout(() => {
    if (!isCreating && props.data?.length) {
      updateChart()
    }
  }, 300)
}, { deep: false })

// Watch for chart type changes
let typeWatchTimeout: NodeJS.Timeout | null = null  
watch(activeChartType, () => {
  if (typeWatchTimeout) clearTimeout(typeWatchTimeout)
  typeWatchTimeout = setTimeout(() => {
    if (!isCreating && props.data?.length) {
      updateChart()
    }
  }, 100)
})

// Lifecycle
onMounted(() => {
  nextTick(() => {
    // Wait for DOM to be fully ready
    setTimeout(() => {
      updateChart()
    }, 200)
  })
})

onUnmounted(() => {
  // Clear flags to prevent any ongoing operations
  isCreating = false
  
  // Clear any pending timeouts
  if (dataWatchTimeout) {
    clearTimeout(dataWatchTimeout)
    dataWatchTimeout = null
  }
  
  if (typeWatchTimeout) {
    clearTimeout(typeWatchTimeout)
    typeWatchTimeout = null
  }
  
  // Destroy chart safely
  if (chart.value) {
    try {
      chart.value.destroy()
    } catch (error) {
      // Ignore cleanup errors
    } finally {
      chart.value = null
    }
  }
})
</script>

<style scoped>
canvas {
  max-height: 24rem;
}
</style>