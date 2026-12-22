import axios from "axios";
import {
  clearSession,
  getAccessToken,
  getRefreshToken,
  saveSession,
} from "./authStorage";

const configuredBaseUrl = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api";
const baseURL = configuredBaseUrl.replace(/\/+$/, "");
const configuredTimeout = Number(import.meta.env.VITE_API_TIMEOUT_MS);
const timeout = Number.isFinite(configuredTimeout) && configuredTimeout > 0 ? configuredTimeout : 60000;

export class ApiError extends Error {
  constructor(message, options = {}) {
    super(message);
    this.name = "ApiError";
    this.status = options.status ?? null;
    this.code = options.code ?? null;
    this.details = options.details ?? null;
    this.isNetworkError = options.isNetworkError ?? false;
    this.isTimeout = options.isTimeout ?? false;
  }
}

function toApiError(error) {
  if (error instanceof ApiError) return error;
  const status = error.response?.status ?? null;
  const payload = error.response?.data;
  const serverMessage = typeof payload?.detail === "string"
    ? payload.detail
    : typeof payload?.message === "string" ? payload.message : null;

  if (error.code === "ECONNABORTED" || error.code === "ETIMEDOUT") {
    return new ApiError("مهلت پاسخ‌گویی سرور به پایان رسید. دوباره تلاش کنید.", {
      status, code: error.code, details: payload ?? null, isTimeout: true,
    });
  }
  if (!error.response) {
    return new ApiError("ارتباط با سرور برقرار نشد. اتصال شبکه و آدرس Backend را بررسی کنید.", {
      code: error.code ?? null, isNetworkError: true,
    });
  }
  return new ApiError(serverMessage || "درخواست با خطا مواجه شد. دوباره تلاش کنید.", {
    status, code: error.code ?? null, details: payload ?? null,
  });
}

const api = axios.create({
  baseURL,
  timeout,
  headers: { Accept: "application/json" },
});

api.interceptors.request.use((config) => {
  const token = getAccessToken();
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

let refreshPromise = null;
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const request = error.config;
    const isAuthRequest = request?.url?.includes("/auth/token/");
    if (error.response?.status === 401 && request && !request._retry && !isAuthRequest && getRefreshToken()) {
      request._retry = true;
      try {
        refreshPromise ||= axios.post(`${baseURL}/auth/token/refresh/`, {
          refresh: getRefreshToken(),
        }, { timeout });
        const refreshed = await refreshPromise;
        saveSession(refreshed.data);
        request.headers.Authorization = `Bearer ${refreshed.data.access}`;
        return api(request);
      } catch (refreshError) {
        clearSession();
        if (typeof window !== "undefined") window.dispatchEvent(new Event("spa:auth-expired"));
        return Promise.reject(toApiError(refreshError));
      } finally {
        refreshPromise = null;
      }
    }
    return Promise.reject(toApiError(error));
  },
);

export function getApiErrorMessage(error) {
  return error instanceof ApiError ? error.message : "خطای پیش‌بینی‌نشده‌ای رخ داد. دوباره تلاش کنید.";
}

export default api;
