/**
 * API client helpers for communicating with the Flask backend.
 * Uses Vite proxy (`/api` -> `http://127.0.0.1:5000`) in development.
 */

export async function fetchMetrics() {
  const res = await fetch('/api/metrics');
  if (!res.ok) throw new Error('Failed to load evaluation metrics');
  return res.json();
}

export async function fetchDiseases() {
  const res = await fetch('/api/diseases');
  if (!res.ok) throw new Error('Failed to load disease knowledge base');
  return res.json();
}

export async function fetchSamples() {
  const res = await fetch('/api/samples');
  if (!res.ok) throw new Error('Failed to load benchmark specimens');
  return res.json();
}

export async function predictUploadedLeaf(file) {
  const formData = new FormData();
  formData.append('image', file);

  const res = await fetch('/api/predict', {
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
  const res = await fetch('/api/predict', {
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
