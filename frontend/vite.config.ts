import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import * as fs from 'fs'
import * as path from 'path'

// Lade API URL: 1. Environment Variable, 2. zentrale .env, 3. Default
function loadApiUrl() {
  // 1. Environment Variable (von Docker)
  if (process.env.VITE_API_URL) {
    return process.env.VITE_API_URL
  }
  // 2. Zentrale .env aus dem websites-Verzeichnis
  const centralEnvPath = path.resolve(__dirname, '../../.env')
  if (fs.existsSync(centralEnvPath)) {
    const content = fs.readFileSync(centralEnvPath, 'utf-8')
    const match = content.match(/^SALARY_VITE_API_URL=(.+)$/m)
    if (match) return match[1].trim()
  }
  // 3. Default
  return 'http://localhost:8002/api'
}

const apiUrl = loadApiUrl()
const apiTarget = apiUrl.replace('/api', '')

const base = process.env.VITE_BASE_URL || '/salary'
// Im Dev-Server ruft der Browser die API same-origin unter <base>/api auf (Gateway bzw. Vite-Proxy).
// Eine absolute URL (localhost:8002) wäre von localhost:8080 aus cross-origin und würde per CORS blockiert.
const devApiPath = base.replace(/\/$/, '') + '/api'

export default defineConfig(({ command }) => ({
  base,
  plugins: [
    vue({
      template: {
        compilerOptions: {
          // Enable Vue DevTools Inspector in development
          isCustomElement: (tag) => false
        }
      }
    })
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    }
  },
  define: {
    // Enable Vue DevTools in development
    __VUE_PROD_DEVTOOLS__: true,
    'import.meta.env.VITE_API_URL': JSON.stringify(command === 'serve' ? devApiPath : apiUrl)
  },
  server: {
    host: '0.0.0.0',
    port: 3002,
    allowedHosts: ['localhost'],
    hmr: {
      host: 'localhost',
      port: 3002,
      clientPort: 3002
    },
    proxy: {
      [devApiPath]: {
        target: apiTarget,
        changeOrigin: true,
        secure: false,
        rewrite: (path: string) => path.replace(new RegExp('^' + devApiPath), '/api')
      },
      '/api': {
        target: apiTarget,
        changeOrigin: true,
        secure: false
      }
    }
  }
}))
