import React from 'react';

export default function DisclaimerPage() {
  return (
    <div>
      <div className="page-header">
        <div
          className="hero-badge"
          style={{
            marginBottom: '12px',
            background: '#FFF9EC',
            borderColor: '#F6DBA2',
            color: '#8A5B00',
          }}
        >
          Phytosanitary Protocol
        </div>
        <h1 className="page-title">Clinical &amp; Agricultural Disclaimer</h1>
        <p className="page-subtitle">
          Transparency, safety standards, and ethical AI in agricultural decision support.
        </p>
      </div>

      <div className="saas-card" style={{ borderLeft: '6px solid #26734D', marginBottom: '20px' }}>
        <h3 style={{ margin: '0 0 10px 0' }}>1. Advisory Purpose Only</h3>
        <p style={{ color: '#5A6B60', fontSize: '0.95rem', lineHeight: 1.6, margin: 0 }}>
          The <strong>AgriAdvisor AI</strong> platform is engineered as an educational and
          preliminary decision-support tool for smallholder farmers and agricultural extension
          workers. It is not a legally binding phytosanitary certificate and does not replace
          on-site clinical examination by certified plant pathologists.
        </p>
      </div>

      <div className="saas-card" style={{ borderLeft: '6px solid #D9822B', marginBottom: '20px' }}>
        <h3 style={{ margin: '0 0 10px 0' }}>2. Chemical Management &amp; Environmental Safety</h3>
        <p style={{ color: '#5A6B60', fontSize: '0.95rem', lineHeight: 1.6, margin: 0 }}>
          Chemical control formulations provided within this application reflect general
          recommendations from the Indian Council of Agricultural Research (ICAR) and state
          agricultural extension guides. <strong>Farmers must always:</strong>
        </p>
        <ul style={{ color: '#5A6B60', fontSize: '0.95rem', lineHeight: 1.7, marginTop: '8px' }}>
          <li>Verify local Central Insecticides Board (CIBRC) approvals for their region.</li>
          <li>Strictly adhere to manufacturer bottle labels for concentration and spray volumes.</li>
          <li>Wear full personal protective equipment (PPE) during mixing and application.</li>
          <li>Observe mandatory Pre-Harvest Intervals (PHI) to guarantee food safety.</li>
        </ul>
      </div>

      <div className="saas-card" style={{ borderLeft: '6px solid #D9534F', marginBottom: '24px' }}>
        <h3 style={{ margin: '0 0 10px 0' }}>3. Confidence Safeguard Architecture</h3>
        <p style={{ color: '#5A6B60', fontSize: '0.95rem', lineHeight: 1.6, margin: 0 }}>
          Deep learning computer vision models may produce false positives when presented with
          blurry lenses, heavy shadows, background soil clutter, or unfamiliar diseases. Our
          platform incorporates an automated <strong>60% confidence safety guard</strong> that
          explicitly refuses to make definitive claims when uncertain.
        </p>
      </div>

      <div
        style={{
          background: '#F0F8F1',
          borderRadius: '16px',
          padding: '24px',
          border: '1px solid #D2E4CC',
        }}
      >
        <h4 style={{ margin: '0 0 6px 0', color: '#1E663F' }}>
          🌾 Agricultural Extension Assistance
        </h4>
        <p style={{ color: '#4A6355', fontSize: '0.92rem', margin: 0 }}>
          For definitive laboratory diagnostic cultures and field inspections, contact your nearest{' '}
          <strong>Krishi Vigyan Kendra (KVK)</strong> or State Agricultural Extension Office.
        </p>
      </div>
    </div>
  );
}
