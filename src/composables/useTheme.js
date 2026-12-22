import { computed, ref, watch } from 'vue'

const STORAGE_KEY = 'smart-paper-analyzer:preferences'
const defaults = {
  theme: 'light',
  accent: 'blue',
  fontScale: 'normal',
  density: 'comfortable',
  language: 'fa',
  analysisLanguage: 'auto',
  showEvidence: true,
  showPageNumbers: true,
  detailLevel: 'balanced',
}

function readPreferences() {
  try {
    return { ...defaults, ...JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}') }
  } catch {
    return { ...defaults }
  }
}

const preferences = ref(readPreferences())
const resolvedTheme = ref('light')
let mediaQuery

function applyPreferences() {
  if (typeof document === 'undefined') return
  const requested = preferences.value.theme
  resolvedTheme.value = requested === 'system'
    ? (mediaQuery?.matches ? 'dark' : 'light')
    : requested

  const root = document.documentElement
  root.dataset.theme = resolvedTheme.value
  root.dataset.accent = preferences.value.accent
  root.dataset.fontScale = preferences.value.fontScale
  root.dataset.density = preferences.value.density
  root.lang = preferences.value.language
  root.dir = preferences.value.language === 'fa' ? 'rtl' : 'ltr'
  root.style.colorScheme = resolvedTheme.value
}

if (typeof window !== 'undefined') {
  mediaQuery = window.matchMedia('(prefers-color-scheme: dark)')
  mediaQuery.addEventListener?.('change', applyPreferences)
  watch(preferences, (value) => {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(value)) } catch { /* storage may be unavailable */ }
    applyPreferences()
  }, { deep: true, immediate: true })
}

export function initializeTheme() {
  applyPreferences()
}

export function useTheme() {
  const isDark = computed(() => resolvedTheme.value === 'dark')
  function update(key, value) {
    preferences.value = { ...preferences.value, [key]: value }
  }
  function reset() {
    preferences.value = { ...defaults }
  }
  return { preferences, resolvedTheme, isDark, update, reset }
}
