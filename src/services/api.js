import axios from 'axios'

const configuredBaseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api'
const baseURL = configuredBaseUrl.replace(/\/+$/, '')
const configuredTimeout = Number(import.meta.env.VITE_API_TIMEOUT_MS)
const timeout = Number.isFinite(configuredTimeout) && configuredTimeout > 0 ? configuredTimeout : 60000

export class ApiError extends Error {
  constructor(message, options = {}) {
    super(message)
    this.name = 'ApiError'
    this.status = options.status ?? null
    this.code = options.code ?? null
    this.details = options.details ?? null
    this.isNetworkError = options.isNetworkError ?? false
    this.isTimeout = options.isTimeout ?? false
  }
}

function toApiError(error) {
  if (error instanceof ApiError) return error
  const status = error.response?.status ?? null
  const payload = error.response?.data
  const serverMessage = typeof payload?.detail === 'string' ? payload.detail : typeof payload?.message === 'string' ? payload.message : null

  if (error.code === 'ECONNABORTED' || error.code === 'ETIMEDOUT') {
    return new ApiError('مهلت پاسخ‌گویی سرور به پایان رسید. دوباره تلاش کنید.', { status, code: error.code, details: payload ?? null, isTimeout: true })
  }
  if (!error.response) {
    return new ApiError('ارتباط با سرور برقرار نشد. اتصال شبکه و آدرس Backend را بررسی کنید.', { code: error.code ?? null, isNetworkError: true })
  }
  return new ApiError(serverMessage || 'درخواست با خطا مواجه شد. دوباره تلاش کنید.', { status, code: error.code ?? null, details: payload ?? null })
}

const api = axios.create({
  baseURL,
  timeout,
  headers: { Accept: 'application/json' },
})

api.interceptors.response.use(
  (response) => response,
  (error) => Promise.reject(toApiError(error)),
)

export function getApiErrorMessage(error) {
  return error instanceof ApiError ? error.message : 'خطای پیش‌بینی‌نشده‌ای رخ داد. دوباره تلاش کنید.'
}

export default api