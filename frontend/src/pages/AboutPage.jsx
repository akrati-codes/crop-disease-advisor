import React, { useEffect, useState } from 'react';
import { fetchMetrics, apiUrl } from '../api/client';

const DEFAULT_METRICS = {
  test_accuracy: 90.98,
  top3_accuracy: 98.93,
  weighted_f1: 90.93,
  macro_f1: 91.15,
  total_test_samples: 654,
};

export default function AboutPage() {
  const [metrics, setMetrics] = useState(DEFAULT_METRICS);
  const [cmTab, setCmTab] = useState('raw');

  useEffect(() => {
    let active = true;
    fetchMetrics()
      .then((data) => {
        if (active && data) setMetrics(data);
      })
      .catch(() => {
        // Retain verified baseline metrics if fetch fails
      });
    return () => {
      active = false;
    };
  }, []);

  return (
    <div>
      <div className="page-header">
        <div className="hero-badge" style={{ marginBottom: '12px' }}>
          Engineering &amp; Architecture
        </div>
        <h1 className="page-title">Deep Learning System Architecture</h1>
        <p className="page-subtitle">
          A transfer learning pipeline built on MobileNetV2, audited on 654 unseen leaf specimens
          with zero data leakage.
        </p>
      </div>

      {/* EXECUTIVE METRICS DISPLAY (4 Stat Tiles) */}
      <div className="grid-4">
        <div className="metric-pill-box">
          <span
            style={{
              fontSize: '0.75rem',
              textTransform: 'uppercase',
              fontWeight: 700,
              color: '#5A6B60',
            }}
          >
            Test Accuracy
          </span>
          <div style={{ fontSize: '2.1rem', fontWeight: 800, color: '#26734D', margin: '4px 0' }}>
            {metrics.test_accuracy}%
          </div>
          <span style={{ fontSize: '0.78rem', color: '#5A6B60' }}>654 Unseen Test Images</span>
        </div>

        <div className="metric-pill-box">
          <span
            style={{
              fontSize: '0.75rem',
              textTransform: 'uppercase',
              fontWeight: 700,
              color: '#5A6B60',
            }}
          >
            Top-3 Accuracy
          </span>
          <div style={{ fontSize: '2.1rem', fontWeight: 800, color: '#26734D', margin: '4px 0' }}>
            {metrics.top3_accuracy}%
          </div>
          <span style={{ fontSize: '0.78rem', color: '#5A6B60' }}>647 / 654 in Top 3</span>
        </div>

        <div className="metric-pill-box">
          <span
            style={{
              fontSize: '0.75rem',
              textTransform: 'uppercase',
              fontWeight: 700,
              color: '#5A6B60',
            }}
          >
            Weighted F1
          </span>
          <div style={{ fontSize: '2.1rem', fontWeight: 800, color: '#26734D', margin: '4px 0' }}>
            {metrics.weighted_f1}%
          </div>
          <span style={{ fontSize: '0.78rem', color: '#5A6B60' }}>
            Precision / Recall Balance
          </span>
        </div>

        <div className="metric-pill-box">
          <span
            style={{
              fontSize: '0.75rem',
              textTransform: 'uppercase',
              fontWeight: 700,
              color: '#5A6B60',
            }}
          >
            Macro F1
          </span>
          <div style={{ fontSize: '2.1rem', fontWeight: 800, color: '#26734D', margin: '4px 0' }}>
            {metrics.macro_f1}%
          </div>
          <span style={{ fontSize: '0.78rem', color: '#5A6B60' }}>Unweighted Class Mean</span>
        </div>
      </div>

      <div className="spacer-28" />

      {/* ARCHITECTURE OVERVIEW & REAL EVALUATION CURVES */}
      <div className="grid-2" style={{ gap: '28px', alignItems: 'start' }}>
        <div>
          <h3 style={{ margin: '0 0 14px 0' }}>📐 MobileNetV2 Transfer Pipeline</h3>
          <pre className="pipeline-ascii">{`Input Leaf Image (RGB)
          │
          ▼
Resizing to (224 × 224 × 3)
          │
          ▼
MobileNetV2 Preprocessing [-1, 1]
          │
          ▼
Pretrained MobileNetV2 Base (ImageNet)
(Extracts 1,280 feature embeddings)
          │
          ▼
Global Average Pooling 2D
          │
          ▼
Dense Feature Layer (256 units + ReLU)
          │
          ▼
Batch Normalization + Dropout (0.3)
          │
          ▼
Dense Softmax Output (15 Disease Classes)`}</pre>

          <div className="saas-card" style={{ marginTop: '18px' }}>
            <h4 style={{ margin: '0 0 6px 0' }}>Why MobileNetV2 for Agriculture?</h4>
            <p style={{ color: '#5A6B60', fontSize: '0.92rem', lineHeight: 1.55, margin: 0 }}>
              MobileNetV2 utilizes <em>depthwise separable convolutions</em> and{' '}
              <em>inverted residuals</em> with linear bottlenecks. This reduces parameter count to
              just 3.25 million (12.4 MB model size), enabling rapid, sub-second inference on
              commodity CPUs and edge mobile devices without sacrificing diagnostic precision.
            </p>
          </div>
        </div>

        <div>
          <h3 style={{ margin: '0 0 14px 0' }}>📈 Evaluation &amp; Performance Plots</h3>
          <div className="plot-card">
            <img
              src={apiUrl('/api/assets/metrics/training_curves.png')}
              alt="Training vs Validation Accuracy & Loss Curves"
            />
            <div className="plot-caption">Training vs Validation Accuracy &amp; Loss Curves</div>
          </div>

          <div className="spacer-20" />

          <div className="tab-list" role="tablist">
            <button
              type="button"
              role="tab"
              aria-selected={cmTab === 'raw'}
              className={`tab-btn ${cmTab === 'raw' ? 'active' : ''}`}
              onClick={() => setCmTab('raw')}
            >
              Raw Count Matrix
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={cmTab === 'norm'}
              className={`tab-btn ${cmTab === 'norm' ? 'active' : ''}`}
              onClick={() => setCmTab('norm')}
            >
              Normalized Recall (%) Matrix
            </button>
          </div>

          {cmTab === 'raw' ? (
            <div className="plot-card">
              <img
                src={apiUrl('/api/assets/metrics/confusion_matrix.png')}
                alt="Confusion Matrix across all 15 Classes on Unseen Test Data (Raw Counts)"
              />
              <div className="plot-caption">
                Confusion Matrix across all 15 Classes on Unseen Test Data (Raw Counts)
              </div>
            </div>
          ) : (
            <div className="plot-card">
              <img
                src={apiUrl('/api/assets/metrics/confusion_matrix_normalized.png')}
                alt="Normalized Confusion Matrix (Per-Class Recall %)"
              />
              <div className="plot-caption">Normalized Confusion Matrix (Per-Class Recall %)</div>
            </div>
          )}
        </div>
      </div>

      <div className="spacer-28" />
      <h3 style={{ margin: '0 0 14px 0' }}>🔍 Error Analysis &amp; Known Real-World Limitations</h3>

      <div className="grid-2">
        <div className="saas-card">
          <h4 style={{ margin: '0 0 8px 0', color: '#123C2E' }}>
            Tomato Target Spot Biological Overlap
          </h4>
          <p style={{ color: '#5A6B60', fontSize: '0.92rem', lineHeight: 1.6, margin: '0 0 10px 0' }}>
            Target Spot (<em>Corynespora cassiicola</em>) achieved{' '}
            <strong>73.33% accuracy</strong> (12 misclassifications out of 45 test images). In 11
            of those 12 cases, the true class was present in the Top-2 or Top-3 predictions.
          </p>
          <p style={{ color: '#5A6B60', fontSize: '0.9rem', lineHeight: 1.5, margin: 0 }}>
            <strong>Biological Cause:</strong> Early-stage Target Spot lesions produce circular
            necrotic brown spots with yellow halos that visually mimic <em>Early Blight</em> and{' '}
            <em>Two-Spotted Spider Mite</em> damage.
          </p>
        </div>

        <div className="saas-card">
          <h4 style={{ margin: '0 0 8px 0', color: '#123C2E' }}>
            Top-3 Recovery &amp; 60% Safety Threshold
          </h4>
          <p style={{ color: '#5A6B60', fontSize: '0.92rem', lineHeight: 1.6, margin: '0 0 10px 0' }}>
            Across all 59 Top-1 errors, exactly <strong>52 errors (88.14%)</strong> have the true
            diagnosis captured in the model&apos;s Top-3 predictions, elevating total Top-3
            accuracy to <strong>98.93%</strong>.
          </p>
          <p style={{ color: '#5A6B60', fontSize: '0.9rem', lineHeight: 1.5, margin: 0 }}>
            <strong>Clinical Safeguard:</strong> Any diagnosis falling below 60% confidence
            automatically suppresses automated chemical/organic recommendations to prevent improper
            treatment on farm fields.
          </p>
        </div>
      </div>
    </div>
  );
}
