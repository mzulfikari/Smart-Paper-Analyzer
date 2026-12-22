import { reactive } from "vue";
import api from "./api";
import {
  clearSession,
  getAccessToken,
  getRefreshToken,
  saveSession,
} from "./authStorage";

export const authState = reactive({ user: null, ready: false });

export async function initializeSession() {
  if (authState.ready) return Boolean(authState.user);
  if (!getAccessToken() && !getRefreshToken()) {
    authState.ready = true;
    return false;
  }
  try {
    const response = await api.get("/auth/me/");
    authState.user = response.data;
    authState.ready = true;
    return true;
  } catch {
    clearSession();
    authState.user = null;
    authState.ready = true;
    return false;
  }
}

export async function signIn(username, password) {
  const response = await api.post("/auth/token/", { username, password });
  saveSession(response.data);
  const profile = await api.get("/auth/me/");
  authState.user = profile.data;
  authState.ready = true;
  return profile.data;
}

export async function signOut() {
  try {
    if (getRefreshToken()) {
      await api.get("/auth/me/");
      const refresh = getRefreshToken();
      if (refresh) await api.post("/auth/logout/", { refresh });
    }
  } catch {
    // Always clear the local session, even when the API is unreachable.
  } finally {
    clearSession();
    authState.user = null;
    authState.ready = true;
  }
}

export function setAuthenticatedUser(user) {
  authState.user = user;
  authState.ready = true;
}

export function hasSession() {
  return Boolean(getAccessToken() || getRefreshToken());
}

if (typeof window !== "undefined") {
  window.addEventListener("spa:auth-expired", () => {
    authState.user = null;
    authState.ready = true;
  });
}
