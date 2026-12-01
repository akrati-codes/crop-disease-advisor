import React, { useState } from 'react';

const MEDAL_CLASSES = ['diff-medal-1', 'diff-medal-2', 'diff-medal-3'];
const RANK_LABELS = ['Primary Diagnosis', 'Alternative 2', 'Alternative 3'];

export default function DiagnosisResult({ result }) {
  const [activeTab, setActiveTab] = useState('symptoms');

  if (!result) return null;

  // CATEGORY B: Genuine Unsupported Plant
  if (
    !result.success &&
    (result.category === 'CATEGORY_B' ||
      (result.error_message || '').includes('Unsupported Plant Detected'))
  ) {
    return (
      <div className="diagnosis-hero" style={{ borderLeft: '6px solid #D9822B' }}>
        <div className="diagnosis-badge-warning">🌿 Unsupported Plant Detected</div>
        <h2 style={{ color: '#8A5B00', margin: '16px 0 10px 0', fontSize: '1.85rem' }}>
          Unsupported Plant Detected!
        </h2>
        <p style={{ color: '#17251D', fontSize: '1.05rem', lineHeight: 1.6, margin: '0 0 14px 0' }}>
          This appears to be a genuine plant image, but our system currently supports only{' '}
          <strong>Bell Pepper, Potato, and Tomato</strong>. Please upload a supported crop leaf.
        </p>
        <div
          style={{
            background: '#FFF9EC',
            borderRadius: '12px',
            padding: '16px 20px',
            border: '1px solid #F6DBA2',
            marginBottom: '16px',
          }}
        >
          <strong style={{ color: '#8A5B00' }}>Botanical Validation Analysis:</strong>
          <p style={{ color: '#5A6B60', fontSize: '0.92rem', margin: '6px 0 0 0', lineHeight: 1.5 }}>
            Our optical foliar analysis confirmed genuine plant tissue and chlorophyll pigments.
            However, deep manifold analysis indicates this specimen belongs to an unsupported
            botanical family (such as Plumeria/Champa, Rose, Neem, or Tulsi). Automated pathology
            advisory is paused to prevent incorrect agricultural recommendations.
          </p>
        </div>
        <div style={{ display: 'flex', gap: '10px', flexWrap: 'wrap' }}>
          <div
            style={{
              background: '#F4F8F5',
              borderRadius: '8px',
              padding: '8px 14px',
              border: '1px solid #D6E8DC',
              fontSize: '0.86rem',
              color: '#123C2E',
            }}
          >
            🫑 <strong>Bell Pepper</strong> (Capsicum annuum)
          </div>
          <div
            style={{
              background: '#F4F8F5',
              borderRadius: '8px',
              padding: '8px 14px',
              border: '1px solid #D6E8DC',
              fontSize: '0.86rem',
              color: '#123C2E',
            }}
          >
            🥔 <strong>Potato</strong> (Solanum tuberosum)
          </div>
          <div
            style={{
              background: '#F4F8F5',
              borderRadius: '8px',
              padding: '8px 14px',
              border: '1px solid #D6E8DC',
              fontSize: '0.86rem',
              color: '#123C2E',
            }}
          >
            🍅 <strong>Tomato</strong> (Solanum lycopersicum)
          </div>
        </div>
      </div>
    );
  }

  // CATEGORY A: Non-Plant / Invalid Image
  if (
    !result.success &&
    (result.category === 'CATEGORY_A' ||
      result.is_leaf === false ||
      (result.error_message || '').includes('Invalid Image Detected'))
  ) {
    return (
      <div className="diagnosis-hero" style={{ borderLeft: '6px solid #D9534F' }}>
        <div className="diagnosis-badge-disease">🚫 Invalid Image Detected</div>
        <h2 style={{ color: '#8A1C14', margin: '16px 0 10px 0', fontSize: '1.85rem' }}>
          Invalid Image Detected!
        </h2>
        <p style={{ color: '#17251D', fontSize: '1.05rem', lineHeight: 1.6, margin: '0 0 14px 0' }}>
          Please upload a clear image of a supported crop leaf to detect plant diseases.
        </p>
        <div
          style={{
            background: '#FDF2F0',
            borderRadius: '12px',
            padding: '16px 20px',
            border: '1px solid #F5C6C0',
          }}
        >
          <strong style={{ color: '#8A1C14' }}>Why was this rejected?</strong>
          <p style={{ color: '#5A6B60', fontSize: '0.92rem', margin: '6px 0 0 0', lineHeight: 1.5 }}>
            Our pre-classification validation analyzed this photograph and determined it does not
            contain plant leaf tissue. Objects like notebooks, documents, mobile phones, laptops,
            human faces, animals, or random photographs are safely rejected before entering the
            disease classification model.
          </p>
        </div>
      </div>
    );
  }

  // Generic server/format error fallback
  if (!result.success) {
    return (
      <div className="alert-error-box">
        ❌ Error during image processing: {result.error_message}
      </div>
    );
  }

  // CATEGORY C: Genuine Supported Crop Specimen
  const top = result.top_prediction;
  const isConfident = Boolean(result.is_confident);
  const advisory = result.advisory;
  const top3 = result.top3_predictions || [];
  const conf = top?.confidence_percentage ?? 0;

  return (
    <div>
      {/* Scenario 1: Low-Confidence Warning (<60%) */}
      {!isConfident && (
        <div className="diagnosis-hero" style={{ borderLeft: '6px solid #D9822B' }}>
          <div className="diagnosis-badge-warning">
            ⚠️ Low Certainty Warning • {conf}% Confidence
          </div>
          <h2 style={{ color: '#8A5B00', margin: '16px 0 8px 0', fontSize: '2rem' }}>
            Inconclusive Specimen Diagnosis
          </h2>
          <p style={{ color: '#5A6B60', fontSize: '1.05rem', lineHeight: 1.6, margin: 0 }}>
            The diagnostic confidence is <strong>{conf}%</strong>, falling below our mandatory 60%
            clinical safety threshold. The system has suspended automated chemical advisory
            generation to prevent incorrect pesticide applications.
          </p>
          <div
            style={{
              background: '#FFF9EC',
              borderRadius: '12px',
              padding: '16px',
              marginTop: '16px',
              border: '1px solid #F6DBA2',
            }}
          >
            <strong style={{ color: '#8A5B00' }}>Recommended Action:</strong>
            <span style={{ color: '#5A6B60' }}>
              {' '}
              Retake the photograph under diffused daylight without shadows, clean the camera lens,
              or consult a physical plant pathologist at your nearest Krishi Vigyan Kendra (KVK).
            </span>
          </div>
        </div>
      )}

      {/* Scenario 2: Healthy Foliage */}
      {isConfident && advisory?.is_healthy && (
        <div className="diagnosis-hero" style={{ borderLeft: '6px solid #26734D' }}>
          <div
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              flexWrap: 'wrap',
              gap: '16px',
            }}
          >
            <div>
              <div className="diagnosis-badge-healthy">
                ✅ Specimen Healthy • No Pathogens Detected
              </div>
              <h2 style={{ margin: '12px 0 4px 0', fontSize: '2.2rem', color: '#123C2E' }}>
                {advisory.condition}
              </h2>
              <p style={{ color: '#5A6B60', fontSize: '1.05rem', margin: 0 }}>
                Host Crop: <strong>{advisory.crop}</strong>
              </p>
            </div>
            <div className="metric-pill-box">
              <span
                style={{
                  fontSize: '0.78rem',
                  textTransform: 'uppercase',
                  color: '#5A6B60',
                  fontWeight: 700,
                }}
              >
                Diagnostic Certainty
              </span>
              <div style={{ fontSize: '2.2rem', fontWeight: 800, color: '#26734D', margin: '2px 0' }}>
                {conf}%
              </div>
              <span style={{ fontSize: '0.8rem', color: '#26734D', fontWeight: 600 }}>
                Optimal Health
              </span>
            </div>
          </div>
        </div>
      )}

      {/* Scenario 3: Confirmed Disease */}
      {isConfident && !advisory?.is_healthy && (
        <div className="diagnosis-hero" style={{ borderLeft: '6px solid #D9534F' }}>
          <div
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              flexWrap: 'wrap',
              gap: '16px',
            }}
          >
            <div>
              <div className="diagnosis-badge-disease">⚠️ Pathogen Detected</div>
              <h2 style={{ margin: '12px 0 4px 0', fontSize: '2.2rem', color: '#8A1C14' }}>
                {advisory?.condition}
              </h2>
              <p style={{ color: '#5A6B60', fontSize: '1.05rem', margin: '0 0 4px 0' }}>
                Host Crop: <strong>{advisory?.crop}</strong>
              </p>
              <p style={{ color: '#5A6B60', fontSize: '0.95rem', margin: 0 }}>
                Pathogen: <em>{advisory?.pathogen}</em>
              </p>
            </div>
            <div className="metric-pill-box">
              <span
                style={{
                  fontSize: '0.78rem',
                  textTransform: 'uppercase',
                  color: '#5A6B60',
                  fontWeight: 700,
                }}
              >
                Diagnostic Certainty
              </span>
              <div style={{ fontSize: '2.2rem', fontWeight: 800, color: '#8A1C14', margin: '2px 0' }}>
                {conf}%
              </div>
              <span style={{ fontSize: '0.8rem', color: '#8A1C14', fontWeight: 600 }}>
                High Severity
              </span>
            </div>
          </div>
        </div>
      )}

      {/* TOP-3 DIFFERENTIAL DIAGNOSES */}
      <h3 style={{ margin: '0 0 14px 0' }}>📊 Top-3 Neural Predictions</h3>
      <div className="grid-3">
        {top3.map((pItem, idx) => (
          <div key={pItem.class_name || idx} className="diff-card">
            <span className={`diff-medal ${MEDAL_CLASSES[idx] || 'diff-medal-3'}`}>
              Rank #{pItem.rank} • {RANK_LABELS[idx] || 'Alternative'}
            </span>
            <h4>{pItem.display_name}</h4>
            <div
              style={{
                display: 'flex',
                justifyContent: 'space-between',
                alignItems: 'center',
                marginBottom: '8px',
              }}
            >
              <span style={{ fontSize: '1.4rem', fontWeight: 800, color: '#123C2E' }}>
                {pItem.confidence_percentage}%
              </span>
              <span style={{ fontSize: '0.8rem', color: '#5A6B60' }}>Certainty</span>
            </div>
            <div className="progress-track">
              <div
                className="progress-fill"
                style={{ width: `${Math.min(pItem.confidence_percentage, 100)}%` }}
              />
            </div>
          </div>
        ))}
      </div>

      {/* AGRONOMIC MANAGEMENT PROTOCOL TABS OR LOW-CONFIDENCE SUPPRESSION */}
      {isConfident && advisory ? (
        <>
          <div className="spacer-28" />
          <h3 style={{ margin: '0 0 14px 0' }}>📋 Clinical Treatment &amp; Management Protocol</h3>

          <div className="tab-list" role="tablist">
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'symptoms'}
              className={`tab-btn ${activeTab === 'symptoms' ? 'active' : ''}`}
              onClick={() => setActiveTab('symptoms')}
            >
              🔍 Symptoms &amp; Causes
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'organic'}
              className={`tab-btn ${activeTab === 'organic' ? 'active' : ''}`}
              onClick={() => setActiveTab('organic')}
            >
              🌿 Organic Biocontrols
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'chemical'}
              className={`tab-btn ${activeTab === 'chemical' ? 'active' : ''}`}
              onClick={() => setActiveTab('chemical')}
            >
              🧪 Chemical Management
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'prevention'}
              className={`tab-btn ${activeTab === 'prevention' ? 'active' : ''}`}
              onClick={() => setActiveTab('prevention')}
            >
              🛡️ Cultural Prevention
            </button>
          </div>

          {activeTab === 'symptoms' && (
            <div className="grid-2">
              <div>
                <h4 style={{ margin: '0 0 12px 0' }}>Primary Morphological Symptoms</h4>
                {(advisory.symptoms || []).map((s, i) => (
                  <div key={i} className="treatment-item-card">
                    <div className="treatment-icon treatment-icon-prev">🔍</div>
                    <div>
                      <strong style={{ color: '#123C2E' }}>{s}</strong>
                    </div>
                  </div>
                ))}
              </div>
              <div>
                <h4 style={{ margin: '0 0 12px 0' }}>Environmental Infection Drivers</h4>
                {(advisory.causes || []).map((c, i) => (
                  <div key={i} className="treatment-item-card">
                    <div className="treatment-icon treatment-icon-prev">🌧️</div>
                    <div>
                      <span style={{ color: '#5A6B60' }}>{c}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeTab === 'organic' && (
            <div>
              <div
                style={{
                  background: '#F0F8F1',
                  borderLeft: '4px solid #26734D',
                  padding: '14px 18px',
                  borderRadius: '10px',
                  marginBottom: '16px',
                }}
              >
                <strong style={{ color: '#1E663F' }}>🌱 Sustainable Agriculture Standard:</strong>{' '}
                <span style={{ color: '#4A6355' }}>
                  Organic treatments protect beneficial soil microbiomes, prevent pathogen
                  resistance, and eliminate synthetic pesticide residues.
                </span>
              </div>
              {(advisory.organic_management || []).map((org, i) => (
                <div key={i} className="treatment-item-card">
                  <div className="treatment-icon treatment-icon-org">🌱</div>
                  <div>
                    <strong style={{ color: '#123C2E' }}>{org}</strong>
                  </div>
                </div>
              ))}
            </div>
          )}

          {activeTab === 'chemical' && (
            <div>
              <div
                style={{
                  background: '#FFF9EC',
                  borderLeft: '4px solid #D9822B',
                  padding: '14px 18px',
                  borderRadius: '10px',
                  marginBottom: '16px',
                }}
              >
                <strong style={{ color: '#8A5B00' }}>
                  ⚠️ Pesticide Safety &amp; Label Compliance:
                </strong>
                <br />
                <span style={{ color: '#5A6B60' }}>
                  Always verify current Central Insecticides Board (CIBRC) registration. Wear full
                  personal protective equipment (PPE), adhere strictly to dilution rates, and
                  observe mandatory Pre-Harvest Intervals (PHI).
                </span>
              </div>
              {(advisory.chemical_management || []).map((chem, i) => (
                <div key={i} className="treatment-item-card">
                  <div className="treatment-icon treatment-icon-chem">🧪</div>
                  <div>
                    <strong style={{ color: '#123C2E' }}>{chem}</strong>
                  </div>
                </div>
              ))}
            </div>
          )}

          {activeTab === 'prevention' && (
            <div>
              <h4 style={{ margin: '0 0 12px 0' }}>Preventative Cultural Practices</h4>
              {(advisory.prevention || []).map((prev, i) => (
                <div key={i} className="treatment-item-card">
                  <div className="treatment-icon treatment-icon-prev">🛡️</div>
                  <div>
                    <strong style={{ color: '#123C2E' }}>{prev}</strong>
                  </div>
                </div>
              ))}
              <div className="spacer-12" />
              <p style={{ fontSize: '0.82rem', color: '#5A6B60', margin: 0 }}>
                <strong>Knowledge Base Source:</strong> {advisory.references}
              </p>
            </div>
          )}
        </>
      ) : (
        <div className="saas-card" style={{ borderLeft: '4px solid #D9822B', marginTop: '24px' }}>
          <h4 style={{ color: '#8A5B00', margin: '0 0 8px 0' }}>
            🛡️ Automated Treatment Protocol Withheld
          </h4>
          <p style={{ color: '#5A6B60', fontSize: '0.95rem', lineHeight: 1.6, margin: 0 }}>
            Because the model&apos;s diagnostic certainty is below the mandatory{' '}
            <strong>60% clinical safety threshold</strong>, chemical and organic treatment protocols
            are suppressed. This phytosanitary safety standard prevents the improper or harmful
            application of agricultural chemicals based on inconclusive diagnoses.
          </p>
          <div style={{ marginTop: '12px', fontSize: '0.92rem', color: '#17251D' }}>
            👉 <strong>Next Steps:</strong> Re-photograph the specimen in diffused natural daylight
            with the leaf filling 70%+ of the frame, or bring a physical sample to your local
            agricultural extension service.
          </div>
        </div>
      )}
    </div>
  );
}
