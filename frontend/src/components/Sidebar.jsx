import React from 'react';

const NAV_ITEMS = [
  'Home',
  'Disease Detection',
  'Disease Advisory',
  'About Project',
  'Disclaimer',
];

export default function Sidebar({ currentPage, onNavigate, mobileOpen, onCloseMobile }) {
  return (
    <>
      <div
        className={`sidebar-overlay ${mobileOpen ? 'open' : ''}`}
        onClick={onCloseMobile}
        aria-hidden="true"
      />
      <aside className={`sidebar ${mobileOpen ? 'open' : ''}`} aria-label="Main Navigation">
        <div>
          <div className="brand-container">
            <div className="brand-icon">🌱</div>
            <div>
              <h2 className="brand-title">AgriAdvisor AI</h2>
              <span className="brand-badge">Horticultural Diagnostic Suite</span>
            </div>
          </div>

          <nav className="nav-radio-group" role="radiogroup" aria-label="Navigation">
            {NAV_ITEMS.map((item) => {
              const isActive = currentPage === item;
              return (
                <button
                  key={item}
                  type="button"
                  role="radio"
                  aria-checked={isActive}
                  className={`nav-radio-btn ${isActive ? 'active' : ''}`}
                  onClick={() => {
                    onNavigate(item);
                    onCloseMobile();
                  }}
                >
                  <span className="nav-radio-dot" aria-hidden="true" />
                  <span>{item}</span>
                </button>
              );
            })}
          </nav>

          <hr className="sidebar-divider" />

          <div className="scope-card">
            <div className="scope-kicker">Indexed Scope</div>
            <div className="scope-heading">3 Target Crops</div>
            <div className="scope-sub">Bell Pepper • Potato • Tomato</div>
            <div className="scope-heading">15 Pathologies</div>
            <div className="scope-sub">Bacterial, Fungal, Viral &amp; Pests</div>
          </div>
        </div>

        <div className="sidebar-footer">
          <span className="sidebar-footer-text">MobileNetV2 • 90.98% Accuracy</span>
        </div>
      </aside>
    </>
  );
}
