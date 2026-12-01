import React, { useState } from 'react';

export default function DiseaseAccordion({ item }) {
  const [expanded, setExpanded] = useState(false);
  const [tab, setTab] = useState('symptoms');

  const { display_name, badge, info } = item;

  return (
    <div className="accordion-card">
      <button
        type="button"
        className="accordion-header"
        aria-expanded={expanded}
        onClick={() => setExpanded((prev) => !prev)}
      >
        <span>
          {display_name} &nbsp;•&nbsp; [{badge}]
        </span>
        <span style={{ fontSize: '0.85rem', color: '#5A6B60' }}>
          {expanded ? '▲' : '▼'}
        </span>
      </button>

      {expanded && (
        <div className="accordion-body">
          <div className="accordion-summary-grid">
            <div>
              <h3 style={{ margin: '0 0 6px 0' }}>{info.condition}</h3>
              <p style={{ margin: '0 0 4px 0', fontSize: '0.94rem' }}>
                <strong>Host Crop:</strong> {info.crop}
              </p>
              <p style={{ margin: 0, fontSize: '0.94rem' }}>
                <strong>Pathogen:</strong> <em>{info.pathogen}</em>
              </p>
            </div>
            <div>
              {info.is_healthy ? (
                <div className="alert-success-box">Normal Vigorous Growth</div>
              ) : (
                <div className="alert-error-box">Active Crop Pathology</div>
              )}
            </div>
          </div>

          <hr className="section-divider" />

          <div className="tab-list" role="tablist">
            <button
              type="button"
              role="tab"
              aria-selected={tab === 'symptoms'}
              className={`tab-btn ${tab === 'symptoms' ? 'active' : ''}`}
              onClick={() => setTab('symptoms')}
            >
              🔍 Symptoms
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={tab === 'causes'}
              className={`tab-btn ${tab === 'causes' ? 'active' : ''}`}
              onClick={() => setTab('causes')}
            >
              🌧️ Causes
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={tab === 'organic'}
              className={`tab-btn ${tab === 'organic' ? 'active' : ''}`}
              onClick={() => setTab('organic')}
            >
              🌱 Organic Control
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={tab === 'chemical'}
              className={`tab-btn ${tab === 'chemical' ? 'active' : ''}`}
              onClick={() => setTab('chemical')}
            >
              🧪 Chemical &amp; Prevention
            </button>
          </div>

          {tab === 'symptoms' && (
            <ul style={{ margin: 0, paddingLeft: '18px', lineHeight: 1.7 }}>
              {(info.symptoms || []).map((s, idx) => (
                <li key={idx}>
                  <strong>{s}</strong>
                </li>
              ))}
            </ul>
          )}

          {tab === 'causes' && (
            <ul style={{ margin: 0, paddingLeft: '18px', lineHeight: 1.7, color: '#5A6B60' }}>
              {(info.causes || []).map((c, idx) => (
                <li key={idx}>{c}</li>
              ))}
            </ul>
          )}

          {tab === 'organic' && (
            <div style={{ lineHeight: 1.8 }}>
              {(info.organic_management || []).map((o, idx) => (
                <div key={idx}>🌱 {o}</div>
              ))}
            </div>
          )}

          {tab === 'chemical' && (
            <div style={{ lineHeight: 1.8 }}>
              <div style={{ fontWeight: 700, marginBottom: '4px' }}>Chemical Guidance:</div>
              {(info.chemical_management || []).map((ch, idx) => (
                <div key={idx}>🧪 {ch}</div>
              ))}
              <div className="spacer-12" />
              <div style={{ fontWeight: 700, marginBottom: '4px' }}>Cultural Prevention:</div>
              {(info.prevention || []).map((p, idx) => (
                <div key={idx}>🛡️ {p}</div>
              ))}
              <p style={{ fontSize: '0.82rem', color: '#5A6B60', margin: '10px 0 0 0' }}>
                <strong>Knowledge Base Source:</strong> {info.references}
              </p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
