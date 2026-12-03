
/**
 * API client helpers for communicating with the Flask backend.
 * Local development uses the Vite proxy.
 * Production uses the Render backend URL.
 */

export const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL ||
  (import.meta.env.PROD
    ? 'https://crop-disease-advisor-api.onrender.com'
    : '')
).replace(/\/$/, '');

export function apiUrl(path) {
  return `${API_BASE_URL}${path}`;
}
export function resolveImageUrl(path) {
  if (!path) return '';

  if (path.startsWith('http://') || path.startsWith('https://')) {
    return path;
  }

  return apiUrl(path);
}

export async function fetchMetrics() {
  const res = await fetch(apiUrl('/api/metrics'));
  if (!res.ok) throw new Error('Failed to load evaluation metrics');
  return res.json();
}

export async function fetchDiseases() {
  const res = await fetch(apiUrl('/api/diseases'));
  if (!res.ok) throw new Error('Failed to load disease knowledge base');
  return res.json();
}

export async function fetchSamples() {
  const res = await fetch(apiUrl('/api/samples'));
  if (!res.ok) throw new Error('Failed to load benchmark specimens');
  return res.json();
}

export async function predictUploadedLeaf(file) {
  const formData = new FormData();
  formData.append('image', file);

  const res = await fetch(apiUrl('/api/predict'), {
    method: 'POST',
    body: formData,
  });

  const data = await res.json().catch(() => ({
    success: false,
    error_message: 'Unable to parse diagnostic response from server.',
  }));

  if (!res.ok && !data.error_message) {
    throw new Error('Prediction request failed');
  }

  return data;
}

export async function predictBenchmarkSample(sampleId) {
  const res = await fetch(apiUrl('/api/predict'), {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ sample_id: sampleId }),
  });

  const data = await res.json().catch(() => ({
    success: false,
    error_message: 'Unable to parse diagnostic response from server.',
  }));

  if (!res.ok && !data.error_message) {
    throw new Error('Prediction request failed');
  }

  return data;
}
