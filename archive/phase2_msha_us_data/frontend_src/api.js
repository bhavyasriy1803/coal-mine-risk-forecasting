const API_BASE = 'http://localhost:8000/api';

// Extracts a human-readable message from a FastAPI error response
async function extractErrorMessage(res) {
  try {
    const body = await res.json();
    if (body && body.detail) {
      if (typeof body.detail === 'string') return body.detail;
      if (Array.isArray(body.detail) && body.detail[0]?.msg) return body.detail[0].msg;
    }
  } catch {}
  return `Request failed (HTTP ${res.status})`;
}

async function fetchAPI(endpoint) {
  let res;
  try {
    res = await fetch(`${API_BASE}${endpoint}`);
  } catch {
    throw new Error('Cannot reach the server. Is the backend running?');
  }
  if (!res.ok) {
    const msg = await extractErrorMessage(res);
    const err = new Error(msg);
    err.status = res.status;
    throw err;
  }
  return res.json();
}

async function postAPI(endpoint, data) {
  let res;
  try {
    res = await fetch(`${API_BASE}${endpoint}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
  } catch {
    throw new Error('Cannot reach the server. Is the backend running?');
  }
  if (!res.ok) {
    const msg = await extractErrorMessage(res);
    const err = new Error(msg);
    err.status = res.status;
    throw err;
  }
  return res.json();
}

export { API_BASE, fetchAPI, postAPI };
