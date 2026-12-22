const STORAGE_KEY = "smart-paper-analyzer:session";

export function readSession() {
  try {
    return JSON.parse(sessionStorage.getItem(STORAGE_KEY) || "{}");
  } catch {
    return {};
  }
}

export function saveSession(tokens) {
  const current = readSession();
  sessionStorage.setItem(STORAGE_KEY, JSON.stringify({
    access: tokens.access || current.access || "",
    refresh: tokens.refresh || current.refresh || "",
  }));
}

export function clearSession() {
  sessionStorage.removeItem(STORAGE_KEY);
}

export function getAccessToken() {
  return readSession().access || "";
}

export function getRefreshToken() {
  return readSession().refresh || "";
}
