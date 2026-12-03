import React from 'react';
import { apiUrl } from '../api/client';

export default function HomePage({ onNavigate }) {
  return (
    <div>
      {/* HERO SPLIT SECTION */}
      <div className="hero-wrapper">
        <div>
          <div className="hero-badge">⚡ Next-Gen Agricultural Intelligence</div>
          <h1 className="hero-headline">
            Healthy Crops.
            <br />
            Smarter Decisions.
          </h1>
          <p className="hero-description">
            Empowering smallholder farmers with instant plant disease detection. Upload a photograph
            of any Bell Pepper, Potato, or Tomato leaf to receive high-precision pathology
            diagnoses, diagnostic certainty metrics, and ICAR-backed treatment protocols.
          </p>
        </div>
        <div className="hero-image-box">
          <img src={apiUrl('/api/assets/ui/hero_leaf.jpg')} alt="Botanical Leaf" />
        </div>
      </div>

      {/* HERO ACTION BUTTONS */}
      <div className="grid-2">
        <button
          type="button"
          className="btn-primary"
          onClick={() => onNavigate('Disease Detection')}
        >
          🚀 Start Disease Detection
        </button>
        <button
          type="button"
          className="btn-secondary"
          onClick={() => onNavigate('Disease Advisory')}
        >
          📚 Explore Diseases
        </button>
      </div>

      <div className="spacer-36" />

      {/* THREE PREMIUM FEATURE CARDS */}
      <div className="grid-3">
        <div className="saas-card">
          <div className="saas-card-icon">🧠</div>
          <h3 className="saas-card-title">Deep Neural Vision</h3>
          <p className="saas-card-desc">
            MobileNetV2 transfer learning extracts deep visual foliar patterns, achieving 90.98%
            verified accuracy on unseen test leaves.
          </p>
        </div>

        <div className="saas-card">
          <div className="saas-card-icon">🌿</div>
          <h3 className="saas-card-title">15 Disease Classes</h3>
          <p className="saas-card-desc">
            Specialized coverage across early &amp; late blights, bacterial spots, viruses, mold,
            and spider mites on staple horticultural crops.
          </p>
        </div>

        <div className="saas-card">
          <div className="saas-card-icon">🛡️</div>
          <h3 className="saas-card-title">Dual-Track Advisory</h3>
          <p className="saas-card-desc">
            Receive differential top-3 probability distributions alongside vetted organic biocontrols
            and responsible chemical spray schedules.
          </p>
        </div>
      </div>

      <div className="spacer-36" />

      {/* TARGET HORTICULTURAL CROPS SHOWCASE */}
      <h3 className="section-heading">🌾 Target Horticultural Crops</h3>
      <p className="section-subheading">
        Specialized diagnostic models trained on the three most vulnerable nightshade crops in
        smallholder agriculture.
      </p>

      <div className="grid-3">
        <div className="crop-card">
          <img src={apiUrl('/api/assets/ui/pepper_crop.jpg')} className="crop-card-img" alt="Bell Pepper" />
          <div className="crop-card-body">
            <h4 className="crop-card-title">Bell Pepper</h4>
            <p className="crop-card-sci">Capsicum annuum</p>
            <div>
              <span className="crop-pill">Bacterial Spot</span>
              <span className="crop-pill">Healthy Foliage</span>
            </div>
          </div>
        </div>

        <div className="crop-card">
          <img src={apiUrl('/api/assets/ui/potato_crop.jpg')} className="crop-card-img" alt="Potato" />
          <div className="crop-card-body">
            <h4 className="crop-card-title">Potato</h4>
            <p className="crop-card-sci">Solanum tuberosum</p>
            <div>
              <span className="crop-pill">Early Blight</span>
              <span className="crop-pill">Late Blight</span>
              <span className="crop-pill">Healthy Foliage</span>
            </div>
          </div>
        </div>

        <div className="crop-card">
          <img src={apiUrl('/api/assets/ui/tomato_crop.jpg')} className="crop-card-img" alt="Tomato" />
          <div className="crop-card-body">
            <h4 className="crop-card-title">Tomato</h4>
            <p className="crop-card-sci">Solanum lycopersicum</p>
            <div>
              <span className="crop-pill">9 Pathologies</span>
              <span className="crop-pill">Healthy Foliage</span>
            </div>
          </div>
        </div>
      </div>

      <div className="spacer-36" />

      {/* HOW IT WORKS (3-STEP PIPELINE) */}
      <h3 className="section-heading">🔄 How It Works</h3>
      <div className="spacer-12" />
      <div className="grid-3">
        <div className="step-node">
          <span className="step-number">Step 01</span>
          <h4 style={{ margin: '0 0 8px 0' }}>Capture Leaf Photo</h4>
          <p style={{ color: '#5A6B60', fontSize: '0.92rem', margin: 0, lineHeight: 1.55 }}>
            Photograph the suspected leaf in natural, diffused daylight. Ensure the leaf blade fills
            70%+ of the frame.
          </p>
        </div>

        <div className="step-node">
          <span className="step-number">Step 02</span>
          <h4 style={{ margin: '0 0 8px 0' }}>AI Neural Analysis</h4>
          <p style={{ color: '#5A6B60', fontSize: '0.92rem', margin: 0, lineHeight: 1.55 }}>
            Our validation layer checks leaf authenticity, then MobileNetV2 evaluates lesion
            morphology and confidence scores.
          </p>
        </div>

        <div className="step-node">
          <span className="step-number">Step 03</span>
          <h4 style={{ margin: '0 0 8px 0' }}>Actionable Advisory</h4>
          <p style={{ color: '#5A6B60', fontSize: '0.92rem', margin: 0, lineHeight: 1.55 }}>
            Review differential top-3 diagnoses, eco-friendly organic biocontrols, and responsible
            chemical spray schedules.
          </p>
        </div>
      </div>

      <div className="spacer-40" />

      {/* BOTTOM CTA BANNER */}
      <div className="cta-banner">
        <div>
          <h2 className="cta-banner-title">
            <span>Ready to Protect Your Harvest?</span>
          </h2>
          <p className="cta-banner-desc">
            <span>Diagnose foliar symptoms in seconds with our validated neural network.</span>
          </p>
        </div>
      </div>

      <div className="spacer-12" />
      <button
        type="button"
        className="btn-secondary"
        onClick={() => onNavigate('Disease Detection')}
      >
        🌱 Launch Disease Diagnostic Suite
      </button>
    </div>
  );
}
