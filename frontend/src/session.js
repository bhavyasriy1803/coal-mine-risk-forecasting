// Sign-in token for the MineSight API, kept for this browser tab only.
const KEY = 'minesight-token';
export const SIGNED_OUT_EVENT = 'minesight:signed-out';

export function getToken() {
  try { return sessionStorage.getItem(KEY); } catch { return null; }
}
export function setToken(token) {
  try { token ? sessionStorage.setItem(KEY, token) : sessionStorage.removeItem(KEY); } catch { /* storage blocked */ }
}

// fetch with the token attached; a 401 means the session ended, so tell the app to show sign-in.
export async function apiFetch(url, options = {}) {
  const token = getToken();
  const headers = { ...(options.headers || {}), ...(token ? { Authorization: `Bearer ${token}` } : {}) };
  let r;
  try { r = await fetch(url, { ...options, headers }); } catch { throw new Error('Cannot reach the MineSight server. Is it running?'); }
  const d = await r.json().catch(() => ({}));
  if (r.status === 401 && !url.endsWith('/auth/login')) {
    setToken(null);
    window.dispatchEvent(new Event(SIGNED_OUT_EVENT));
  }
  if (!r.ok) throw new Error(typeof d.detail === 'string' ? d.detail : `Request failed (${r.status})`);
  return d;
}
