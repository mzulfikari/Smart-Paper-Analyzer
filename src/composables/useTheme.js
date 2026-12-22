import { computed, ref, watch } from 'vue'

const STORAGE_KEY = 'smart-paper-analyzer:preferences'

const defaults = Object.freeze({
  theme: 'light',
  accent: 'blue',
  fontScale: 'normal',
  density: 'comfortable',
  language: 'fa',
  analysisLanguage: 'auto',
  showEvidence: true,
  showPageNumbers: true,
  detailLevel: 'balanced',
})

const allowedValues = {
  theme: ['light', 'dark', 'system'],
  accent: ['blue', 'indigo', 'teal'],
  fontScale: ['compact', 'normal', 'large'],
  density: ['comfortable', 'compact'],
  language: ['fa'],
  analysisLanguage: ['auto', 'fa', 'en'],
  detailLevel: ['concise', 'balanced', 'detailed'],
}

function normalizePreferences(value = {}) {
  const source = value && typeof value === 'object' && !Array.isArray(value) ? value : {}
  const normalized = { ...defaults }

  for (const [key, allowed] of Object.entries(allowedValues)) {
    if (allowed.includes(source[key])) normalized[key] = source[key]
  }

  normalized.showEvidence = typeof source.showEvidence === 'boolean'
    ? source.showEvidence
    : defaults.showEvidence
  normalized.showPageNumbers = typeof source.showPageNumbers === 'boolean'
    ? source.showPageNumbers
    : defaults.showPageNumbers

  return normalized
}

function readPreferences() {
  if (typeof window === 'undefined') return { ...defaults }

  try {
    const stored = window.localStorage.getItem(STORAGE_KEY)
    return normalizePreferences(stored ? JSON.parse(stored) : {})
  } catch {
    return { ...defaults }
  }
}

const preferences = ref(readPreferences())
const resolvedTheme = ref('light')
let mediaQuery

function applyPreferences() {
  if (typeof document === 'undefined') return

  const requestedTheme = preferences.value.theme
  resolvedTheme.value = requestedTheme === 'system'
    ? (mediaQuery?.matches ? 'dark' : 'light')
    : requestedTheme

  const root = document.documentElement
  root.dataset.theme = resolvedTheme.value
  root.dataset.accent = preferences.value.accent
  root.dataset.fontScale = preferences.value.fontScale
  root.dataset.density = preferences.value.density

  // The interface is currently Persian-only. English is intentionally not
  // accepted until all visible UI strings have real translations.
  root.lang = 'fa'
  root.dir = 'rtl'
  root.style.colorScheme = resolvedTheme.value
}

if (typeof window !== 'undefined') {
  mediaQuery = typeof window.matchMedia === 'function'
    ? window.matchMedia('(prefers-color-scheme: dark)')
    : null

  if (typeof mediaQuery?.addEventListener === 'function') {
    mediaQuery.addEventListener('change', applyPreferences)
  } else {
    mediaQuery?.addListener?.(applyPreferences)
  }

  watch(
    preferences,
    (value) => {
      try {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(normalizePreferences(value)))
      } catch {
        // Preferences still work for the current session when storage is blocked.
      }
      applyPreferences()
    },
    { deep: true, immediate: true },
  )
}

export function initializeTheme() {
  applyPreferences()
}

export function useTheme() {
  const isDark = computed(() => resolvedTheme.value === 'dark')

  function update(key, value) {
    if (!Object.hasOwn(defaults, key)) return
    preferences.value = normalizePreferences({ ...preferences.value, [key]: value })
  }

  function reset() {
    preferences.value = { ...defaults }
  }

  return { preferences, resolvedTheme, isDark, update, reset }
}
