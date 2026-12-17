const API_BASE = "/api";

/**
 * Shared helper for same-origin API calls.
 * @param {string} path Path beginning with "/" after /api.
 * @param {RequestInit} options Fetch options.
 * @returns {Promise<any>} Parsed JSON response.
 */
export async function apiFetch(path, options = {}) {
  const suffix = path.startsWith("/") ? path : `/${path}`;
  const response = await fetch(`${API_BASE}${suffix}`, {
    credentials: "same-origin",
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
  });

  const payload = await response.json().catch(() => null);

  if (!response.ok) {
    const error = new Error(payload?.error?.message || "Request failed");
    error.code = payload?.error?.code || "REQUEST_FAILED";
    error.status = response.status;
    throw error;
  }

  return payload;
}
