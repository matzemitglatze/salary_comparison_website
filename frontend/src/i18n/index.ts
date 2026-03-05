import { createI18n } from 'vue-i18n'

const messages = {
  de: {
    app: {
      title: 'Gehaltsvergleich'
    },
    compare: {
      title: 'Gehälter vergleichen',
      selectCity: 'Stadt auswählen',
      salary: 'Gehalt',
      currency: 'Währung',
      calculate: 'Berechnen',
      results: 'Ergebnisse'
    }
  },
  en: {
    app: {
      title: 'Salary Comparison'
    },
    compare: {
      title: 'Compare Salaries',
      selectCity: 'Select City',
      salary: 'Salary',
      currency: 'Currency',
      calculate: 'Calculate',
      results: 'Results'
    }
  },
  fr: {
    app: {
      title: 'Comparaison de salaires'
    },
    compare: {
      title: 'Comparer les salaires',
      selectCity: 'Sélectionner une ville',
      salary: 'Salaire',
      currency: 'Devise',
      calculate: 'Calculer',
      results: 'Résultats'
    }
  },
  es: {
    app: {
      title: 'Comparación de salarios'
    },
    compare: {
      title: 'Comparar salarios',
      selectCity: 'Seleccionar ciudad',
      salary: 'Salario',
      currency: 'Moneda',
      calculate: 'Calcular',
      results: 'Resultados'
    }
  }
}

// URL-Parameter lesen
const urlParams = new URLSearchParams(window.location.search)
const langFromUrl = urlParams.get('lang')
const isEmbedded = urlParams.get('embedded') === 'true'

// Sprache bestimmen: URL > localStorage > 'de'
const initialLocale = langFromUrl || 
  (!isEmbedded ? (localStorage.getItem('language') || 'de') : 'de')

const i18n = createI18n({
  legacy: false,
  locale: initialLocale,
  fallbackLocale: 'en',
  messages
})

export default i18n
export { isEmbedded }
