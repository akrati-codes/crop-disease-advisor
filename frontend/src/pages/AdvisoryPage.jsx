import React, { useEffect, useState } from 'react';
import { fetchDiseases } from '../api/client';
import DiseaseAccordion from '../components/DiseaseAccordion';

export default function AdvisoryPage() {
  const [diseases, setDiseases] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [cropFilter, setCropFilter] = useState('All Crops');

  useEffect(() => {
    let active = true;
    fetchDiseases()
      .then((data) => {
        if (active) {
          setDiseases(data.diseases || []);
          setLoading(false);
        }
      })
      .catch(() => {
        if (active) {
          setError('Unable to load disease profiles from the server.');
          setLoading(false);
        }
      });
    return () => {
      active = false;
    };
  }, []);

  const filtered = diseases.filter((item) => {
    if (cropFilter === 'Bell Pepper' && !item.class_name.includes('Pepper')) return false;
    if (cropFilter === 'Potato' && !item.class_name.includes('Potato')) return false;
    if (cropFilter === 'Tomato' && !item.class_name.includes('Tomato')) return false;

    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase();
      const matchClass = item.class_name.toLowerCase().includes(q);
      const matchCond = (item.info?.condition || '').toLowerCase().includes(q);
      const matchPathogen = (item.info?.pathogen || '').toLowerCase().includes(q);
      return matchClass || matchCond || matchPathogen;
    }
    return true;
  });

  return (
    <div>
      <div className="page-header">
        <div className="hero-badge" style={{ marginBottom: '12px' }}>
          Agronomic Repository
        </div>
        <h1 className="page-title">Crop Disease Advisory Library</h1>
        <p className="page-subtitle">
          Search and review pathology profiles, symptoms, biocontrols, and management protocols
          for all 15 indexed conditions.
        </p>
      </div>

      <div className="search-filter-grid">
        <div>
          <label className="field-label" htmlFor="disease-search-input">
            🔍 Search by disease or pathogen name:
          </label>
          <input
            id="disease-search-input"
            type="text"
            className="text-input"
            placeholder="e.g. Early Blight, Xanthomonas, Virus..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
        </div>
        <div>
          <label className="field-label" htmlFor="crop-filter-select">
            Filter by crop:
          </label>
          <select
            id="crop-filter-select"
            className="select-input"
            value={cropFilter}
            onChange={(e) => setCropFilter(e.target.value)}
          >
            <option value="All Crops">All Crops</option>
            <option value="Bell Pepper">Bell Pepper</option>
            <option value="Potato">Potato</option>
            <option value="Tomato">Tomato</option>
          </select>
        </div>
      </div>

      {loading ? (
        <div style={{ marginTop: '20px' }} className="spinner-banner">
          <div className="spinner-ring" />
          <span>Loading 15 indexed pathology profiles...</span>
        </div>
      ) : error ? (
        <div style={{ marginTop: '20px' }} className="alert-error-box">
          {error}
        </div>
      ) : (
        <>
          <p
            style={{
              color: '#5A6B60',
              fontWeight: 600,
              fontSize: '0.92rem',
              margin: '16px 0 14px',
            }}
          >
            Showing <strong>{filtered.length}</strong> condition profiles:
          </p>

          {filtered.map((item) => (
            <DiseaseAccordion key={item.class_name} item={item} />
          ))}
        </>
      )}
    </div>
  );
}
