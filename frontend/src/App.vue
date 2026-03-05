<template>
  <div id="app" :class="[
    isEmbedded ? '' : 'min-h-screen bg-gray-50 dark:bg-gray-900', 
    isDarkMode ? 'dark' : ''
  ]">
    <!-- Navigation for non-embedded mode -->
    <nav v-if="!isEmbedded" class="bg-white dark:bg-gray-800 shadow-sm border-b border-gray-200 dark:border-gray-700 px-4 py-3">
      <div class="max-w-7xl mx-auto flex justify-between items-center">
        <div class="font-semibold text-gray-800 dark:text-gray-100">
          {{ $t('app.title') }}
        </div>
        <div class="flex items-center space-x-4">
          <LanguageSelector />
        </div>
      </div>
    </nav>
    
    <main>
      <RouterView />
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, nextTick } from 'vue'
import { RouterView } from 'vue-router'
import LanguageSelector from '@/components/LanguageSelector.vue'

// Check if running in embedded mode
const isEmbedded = ref(false)

const isDarkMode = ref(false)

// iframe height communication
let lastSentHeight = 0

function sendHeightToParent() {
  if (window.parent !== window && isEmbedded.value) {
    // Wait for content to be fully rendered
    nextTick(() => {
      setTimeout(() => {
        const appElement = document.getElementById('app')
        if (appElement) {
          // Reset any previous calculations to get accurate measurement
          document.body.style.height = 'auto'
          document.documentElement.style.height = 'auto'
          
          // Get the actual content height without accumulated padding
          const contentHeight = appElement.scrollHeight
          const viewportHeight = window.innerHeight
          
          // Use the actual content height, not the accumulated values
          const actualHeight = Math.max(contentHeight, 400) // Minimum 400px
          
          const finalHeight = actualHeight + 20 // Only small padding
          
          // Only send if height has changed significantly (more than 15px)
          if (Math.abs(finalHeight - lastSentHeight) > 15) {
            lastSentHeight = finalHeight
            window.parent.postMessage({
              type: 'heightUpdate',
              height: finalHeight
            }, '*')
          }
        }
      }, 100)
    })
  }
}

// Handle resize requests from parent
function handleParentMessage(event: MessageEvent) {
  if (event.data && event.data.type === 'requestHeight') {
    nextTick(() => {
      sendHeightToParent()
    })
  }
  
  // Handle settings updates from parent (language/theme changes)
  if (event.data && event.data.type === 'setSettings') {
    if (event.data.language) {
      // Update language using the setLanguage helper function
      import('@/i18n').then(({ setLanguage }) => {
        setLanguage(event.data.language)
      })
    }
    
    if (event.data.theme) {
      // Update theme
      const isNewDarkMode = event.data.theme === 'dark'
      isDarkMode.value = isNewDarkMode
      
      if (isNewDarkMode) {
        document.documentElement.classList.add('dark')
        document.body.classList.add('dark')
      } else {
        document.documentElement.classList.remove('dark')
        document.body.classList.remove('dark')
      }
    }
  }
}

// Observe content changes for height updates
let resizeObserver: ResizeObserver | null = null

onMounted(() => {
  // URL-Parameter lesen
  const urlParams = new URLSearchParams(window.location.search)
  
  // Check embedded mode
  isEmbedded.value = urlParams.get('embedded') === 'true'
  
  // Dark Mode lesen
  const themeParam = urlParams.get('theme')
  isDarkMode.value = themeParam === 'dark'
  
  // Dark Mode auf DOM anwenden
  if (isDarkMode.value) {
    document.documentElement.classList.add('dark')
    document.body.classList.add('dark')
  }
  
  // Add embedded class to body if in embedded mode
  if (isEmbedded.value) {
    document.body.classList.add('embedded')
  }

  // Setup iframe communication and height observation if embedded
  if (isEmbedded.value) {
    // Listen for height requests from parent
    window.addEventListener('message', handleParentMessage)
    
    // Setup ResizeObserver to watch for content changes
    resizeObserver = new ResizeObserver((entries) => {
      sendHeightToParent()
    })
    
    // Observe the app root element
    const appElement = document.getElementById('app')
    if (appElement) {
      resizeObserver.observe(appElement)
    }
    
    // Send initial height with reasonable delays
    sendHeightToParent()
    setTimeout(sendHeightToParent, 1000) // Only one retry after 1 second
    
    // Also observe DOM changes
    const mutationObserver = new MutationObserver((mutations) => {
      let shouldUpdate = false
      mutations.forEach((mutation) => {
        if (mutation.type === 'childList' || mutation.type === 'attributes') {
          shouldUpdate = true
        }
      })
      if (shouldUpdate) {
        sendHeightToParent()
      }
    })
    
    mutationObserver.observe(document.body, {
      childList: true,
      subtree: true,
      attributes: true,
      attributeFilter: ['style', 'class']
    })
    
    // Listen for route changes
    window.addEventListener('popstate', sendHeightToParent)
  }
})
</script>

<style>
#app {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

/* Embedded mode specific styles */
.bg-transparent {
  background: transparent !important;
  min-height: auto !important;
}

.bg-transparent main {
  padding-bottom: 0;
}

/* Ensure no extra margins in embedded mode */
body.embedded {
  margin: 0;
  padding: 0;
  overflow-x: hidden;
}
</style>
