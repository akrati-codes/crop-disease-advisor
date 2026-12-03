import { useState, useRef, useEffect } from 'react';
import {
  fetchSamples,
  predictBenchmarkSample,
  predictUploadedLeaf,
  resolveImageUrl
} from '../api/client';
import DiagnosisResult from '../components/DiagnosisResult';

export default function DetectionPage() {
  const [inputTab, setInputTab] = useState('upload');
  const [samples, setSamples] = useState([]);
  const [samplesError, setSamplesError] = useState(null);

  const [uploadedFile, setUploadedFile] = useState(null);
  const [uploadPreviewUrl, setUploadPreviewUrl] = useState(null);
  const [selectedSampleId, setSelectedSampleId] = useState('');

  const [dragOver, setDragOver] = useState(false);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [requestError, setRequestError] = useState(null);

  const fileInputRef = useRef(null);

  useEffect(() => {
    let active = true;
    fetchSamples()
      .then((data) => {
        if (active) setSamples(data.samples || []);
      })
      .catch(() => {
        if (active) setSamplesError('Unable to load benchmark specimens from server.');
      });
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    return () => {
      if (uploadPreviewUrl) {
        URL.revokeObjectURL(uploadPreviewUrl);
      }
    };
  }, [uploadPreviewUrl]);

  const handleSelectFile = (file) => {
    if (!file) return;
    if (uploadPreviewUrl) {
      URL.revokeObjectURL(uploadPreviewUrl);
    }
    setUploadedFile(file);
    setUploadPreviewUrl(URL.createObjectURL(file));
    setSelectedSampleId('');
    setResult(null);
    setRequestError(null);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setDragOver(false);
    const file = e.dataTransfer?.files?.[0];
    if (file) handleSelectFile(file);
  };

  const handleSampleChange = (e) => {
    const nextSampleId = e.target.value;
    if (nextSampleId) {
      if (uploadPreviewUrl) {
        URL.revokeObjectURL(uploadPreviewUrl);
      }
      setUploadedFile(null);
      setUploadPreviewUrl(null);
      if (fileInputRef.current) {
        fileInputRef.current.value = '';
      }
    }
    setSelectedSampleId(nextSampleId);
    setResult(null);
    setRequestError(null);
  };

  const handleReset = () => {
    if (uploadPreviewUrl) {
      URL.revokeObjectURL(uploadPreviewUrl);
    }
    setUploadedFile(null);
    setUploadPreviewUrl(null);
    setSelectedSampleId('');
    setResult(null);
    setRequestError(null);
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const selectedSampleObj = samples.find((s) => s.id === selectedSampleId) || null;
  // Priority routing: uploaded file takes precedence over benchmark sample (matches Streamlit)
  const activeMode = uploadedFile ? 'upload' : selectedSampleObj ? 'sample' : null;
  const activePreviewUrl =
    activeMode === 'upload'
      ? uploadPreviewUrl
      : activeMode === 'sample'
      ? resolveImageUrl(selectedSampleObj.image_url)
      : null;

  const handleAnalyze = async () => {
    if (!activeMode) return;
    setLoading(true);
    setRequestError(null);
    setResult(null);
    try {
      const response =
        activeMode === 'upload'
          ? await predictUploadedLeaf(uploadedFile)
          : await predictBenchmarkSample(selectedSampleObj.id);
      setResult(response);
    } catch (err) {
      setRequestError(err.message || 'Unable to reach diagnostic API.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <div className="page-header">
        <div className="hero-badge" style={{ marginBottom: '12px' }}>
          Neural Vision Workbench
        </div>
        <h1 className="page-title">Intelligent Leaf Disease Diagnosis</h1>
        <p className="page-subtitle">
          Upload a high-resolution photograph of a Pepper, Potato, or Tomato leaf. Our neural model
          analyzes foliar lesion patterns, computes probability distributions, and delivers a
          clinical treatment plan.
        </p>
      </div>

      <div className="workbench-grid">
        {/* LEFT COLUMN: 1. Input Specimen */}
        <div>
          <h4 style={{ margin: '0 0 12px 0' }}>1. Input Specimen</h4>

          <div className="tab-list" role="tablist">
            <button
              type="button"
              role="tab"
              aria-selected={inputTab === 'upload'}
              className={`tab-btn ${inputTab === 'upload' ? 'active' : ''}`}
              onClick={() => setInputTab('upload')}
            >
              📤 Upload Leaf Photo
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={inputTab === 'benchmark'}
              className={`tab-btn ${inputTab === 'benchmark' ? 'active' : ''}`}
              onClick={() => setInputTab('benchmark')}
            >
              🔬 Benchmark Specimen
            </button>
          </div>

          {inputTab === 'upload' ? (
            <div>
              <div style={{ marginBottom: '8px' }}>
                <span className="format-pill">JPG</span>
                <span className="format-pill">JPEG</span>
                <span className="format-pill">PNG</span>
              </div>

              <div
                className={`uploader-outer ${dragOver ? 'drag-over' : ''}`}
                onDragOver={(e) => {
                  e.preventDefault();
                  setDragOver(true);
                }}
                onDragLeave={() => setDragOver(false)}
                onDrop={handleDrop}
              >
                <div className="uploader-inner">
                  <div>
                    <div style={{ fontWeight: 600, fontSize: '0.94rem', color: '#17251D' }}>
                      Drag and drop file here
                    </div>
                    <div style={{ fontSize: '0.82rem', color: '#5A6B60', marginTop: '4px' }}>
                      Upload field leaf photograph • JPG, JPEG, PNG (Max 16MB)
                    </div>
                  </div>
                  <input
                    ref={fileInputRef}
                    type="file"
                    accept=".jpg,.jpeg,.png,image/jpeg,image/png"
                    style={{ display: 'none' }}
                    onChange={(e) => handleSelectFile(e.target.files?.[0])}
                  />
                  <button
                    type="button"
                    className="uploader-btn"
                    onClick={() => fileInputRef.current?.click()}
                  >
                    Browse files
                  </button>
                </div>

                {uploadedFile && (
                  <div className="uploaded-file-pill">
                    <span>
                      📄 <strong>{uploadedFile.name}</strong> (
                      {(uploadedFile.size / 1024).toFixed(1)} KB)
                    </span>
                    <button
                      type="button"
                      className="file-remove-btn"
                      aria-label="Remove uploaded file"
                      onClick={() => {
                        if (uploadPreviewUrl) URL.revokeObjectURL(uploadPreviewUrl);
                        setUploadedFile(null);
                        setUploadPreviewUrl(null);
                        setResult(null);
                        if (fileInputRef.current) fileInputRef.current.value = '';
                      }}
                    >
                      ✕
                    </button>
                  </div>
                )}
              </div>

              <div className="tip-card">
                <strong style={{ color: '#123C2E', fontSize: '0.88rem' }}>
                  📸 Best Photography Practices:
                </strong>
                <ul
                  style={{
                    color: '#5A6B60',
                    fontSize: '0.82rem',
                    margin: '6px 0 0 0',
                    paddingLeft: '18px',
                    lineHeight: 1.5,
                  }}
                >
                  <li>
                    <strong>Natural Daylight:</strong> Avoid harsh direct flashlight glare or deep
                    dark shadows.
                  </li>
                  <li>
                    <strong>Fill the Frame:</strong> Let the affected leaf blade cover 70%+ of the
                    picture.
                  </li>
                  <li>
                    <strong>Single Specimen:</strong> Avoid photographing multiple overlapping
                    plants or hands.
                  </li>
                </ul>
              </div>
            </div>
          ) : (
            <div className="benchmark-panel">
              <label className="field-label" htmlFor="benchmark-sample-select">
                Benchmark Test Specimens
              </label>
              <p style={{ color: '#5A6B60', fontSize: '0.88rem', margin: '0 0 10px 0' }}>
                Select a pre-verified test image from the independent benchmark evaluation set:
              </p>
              {samplesError ? (
                <div className="alert-error-box">{samplesError}</div>
              ) : (
                <select
                  id="benchmark-sample-select"
                  aria-label="Benchmark Test Specimens"
                  className="select-input"
                  value={selectedSampleId}
                  onChange={handleSampleChange}
                >
                  <option value="">-- Select a test image --</option>
                  {samples.map((sample) => (
                    <option key={sample.id} value={sample.id}>
                      {sample.label}
                    </option>
                  ))}
                </select>
              )}
              {samples.length > 0 && (
                <p style={{ color: '#5A6B60', fontSize: '0.8rem', margin: '10px 0 0 0' }}>
                  {samples.length} preloaded benchmark specimens available for immediate testing.
                </p>
              )}
            </div>
          )}

          {activeMode && (
            <>
              <div className="spacer-12" />
              <button type="button" className="btn-secondary" onClick={handleReset}>
                🔄 Clear Specimen / Reset
              </button>
            </>
          )}
        </div>

        {/* RIGHT COLUMN: 2. Specimen Preview */}
        <div>
          <h4 style={{ margin: '0 0 12px 0' }}>2. Specimen Preview</h4>
          {activePreviewUrl ? (
            <div>
              <div className="preview-card">
                <img
                  src={activePreviewUrl}
                  alt="Active Foliage Specimen"
                  className="preview-img"
                />
                <div className="preview-caption">Active Foliage Specimen</div>
              </div>
              <div className="spacer-12" />
              <button
                type="button"
                className="btn-primary"
                disabled={loading}
                onClick={handleAnalyze}
              >
                {loading ? 'Analyzing...' : '🔬 Analyze Leaf Specimen'}
              </button>
            </div>
          ) : (
            <div className="preview-placeholder">
              <div style={{ fontSize: '3rem', marginBottom: '12px', color: '#8EBF78' }}>🍃</div>
              <h4 style={{ margin: '0 0 6px 0', color: '#123C2E' }}>Awaiting Specimen</h4>
              <p style={{ color: '#5A6B60', fontSize: '0.92rem', margin: 0, maxWidth: '280px' }}>
                Upload a leaf photo or pick a pre-loaded test specimen to inspect.
              </p>
            </div>
          )}
        </div>
      </div>

      {/* DIAGNOSTIC OUTPUT SECTION */}
      {loading && (
        <>
          <div className="spacer-20" />
          <hr className="section-divider" />
          <div className="spinner-banner">
            <div className="spinner-ring" />
            <span>Executing MobileNetV2 inference &amp; extracting morphological patterns...</span>
          </div>
        </>
      )}

      {requestError && (
        <>
          <div className="spacer-20" />
          <hr className="section-divider" />
          <div className="alert-error-box">❌ {requestError}</div>
        </>
      )}

      {result && !loading && (
        <>
          <div className="spacer-20" />
          <hr className="section-divider" />
          <DiagnosisResult result={result} />
        </>
      )}
    </div>
  );
}
