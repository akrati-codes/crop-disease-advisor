import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import HomePage from './pages/HomePage';
import DetectionPage from './pages/DetectionPage';
import AdvisoryPage from './pages/AdvisoryPage';
import AboutPage from './pages/AboutPage';
import DisclaimerPage from './pages/DisclaimerPage';

export default function App() {
  const [currentPage, setCurrentPage] = useState('Home');
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const handleNavigate = (pageName) => {
    setCurrentPage(pageName);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <div className="app-shell">
      <header className="mobile-topbar">
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
          <span style={{ fontSize: '1.25rem' }}>🌱</span>
          <strong style={{ fontFamily: 'Outfit, sans-serif', fontSize: '1.1rem' }}>
            AgriAdvisor AI
          </strong>
        </div>
        <button
          type="button"
          className="mobile-menu-btn"
          aria-label="Toggle Navigation Menu"
          aria-expanded={mobileMenuOpen}
          onClick={() => setMobileMenuOpen((prev) => !prev)}
        >
          ☰ Menu
        </button>
      </header>

      <Sidebar
        currentPage={currentPage}
        onNavigate={handleNavigate}
        mobileOpen={mobileMenuOpen}
        onCloseMobile={() => setMobileMenuOpen(false)}
      />

      <main className="main-workspace">
        <div className="main-inner">
          {currentPage === 'Home' && <HomePage onNavigate={handleNavigate} />}
          {currentPage === 'Disease Detection' && <DetectionPage />}
          {currentPage === 'Disease Advisory' && <AdvisoryPage />}
          {currentPage === 'About Project' && <AboutPage />}
          {currentPage === 'Disclaimer' && <DisclaimerPage />}
        </div>
      </main>
    </div>
  );
}
