import { createI18n } from 'vue-i18n'
import de from './locales/de.json'
import en from './locales/en.json'
import fr from './locales/fr.json'
import es from './locales/es.json'

const messages = {
  de,
  en,
  fr,
  es
}

// Get language from URL parameters, localStorage, or browser
function getInitialLocale(): string {
  // 1. Check URL parameter
  const urlParams = new URLSearchParams(window.location.search)
  const langParam = urlParams.get('lang')
  if (langParam && messages[langParam as keyof typeof messages]) {
    return langParam
  }
  
  // 2. Check localStorage
  const savedLang = localStorage.getItem('salary-comparison-language')
  if (savedLang && messages[savedLang as keyof typeof messages]) {
    return savedLang
  }
  
  // 3. Check browser language
  const browserLang = navigator.language.split('-')[0]
  if (messages[browserLang as keyof typeof messages]) {
    return browserLang
  }
  
  // 4. Default to German
  return 'de'
}

const i18n = createI18n({
  locale: getInitialLocale(),
  fallbackLocale: 'en',
  messages,
  legacy: false,
  globalInjection: true
})

export default i18n

// Export available languages
export const availableLanguages = [
  { code: 'de', name: 'Deutsch', flag: '🇩🇪' },
  { code: 'en', name: 'English', flag: '🇺🇸' },
  { code: 'fr', name: 'Français', flag: '🇫🇷' },
  { code: 'es', name: 'Español', flag: '🇪🇸' }
]

// Helper function to get current locale
export function getCurrentLocale(): string {
  return i18n.global.locale.value as string
}

// Helper function to change language
export function setLanguage(locale: string) {
  if (messages[locale as keyof typeof messages]) {
    i18n.global.locale.value = locale as any
    localStorage.setItem('salary-comparison-language', locale)
    
    // Update URL parameter
    const url = new URL(window.location.href)
    url.searchParams.set('lang', locale)
    window.history.replaceState(null, '', url.toString())
  }
}