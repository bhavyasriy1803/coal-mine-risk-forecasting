import { useState, useEffect } from 'react';
import { fetchAPI } from '../api';
import { featureLabel } from '../featureLabels';
import { Shield } from 'lucide-react';

const RISK_COLORS = { Low: 'var(--risk-low)', Medium: 'var(--risk-medium)', High: 'var(--risk-high)' };

// selectedMineId — the mine ID currently held in App-level shared state
// selectedYear   — the year associated with that mine (or empty)
// onMineSelected — callback to update shared state after a successful prediction
export default function RiskPrediction({ selectedMineId = '', selectedYear = '', onMineSelected }) {
  const [mineId, setMineId] = useState(selectedMineId);
  // Random Forest gave the best macro F1 and high-risk recall on the 2021–2024 test set,
  // so it is used as the single prediction model here.
  const model = 'random_forest';
  const [result, setResult] = useState(null);
  const [shapResult, setShapResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [shapLoading, setShapLoading] = useState(false);
  const [error, setError] = useState('');

  // If the user navigates back to Risk Forecast while a shared mine is set,
  // pre-fill the input so the field reflects the active mine.
  useEffect(() => {
    if (selectedMineId && selectedMineId !== mineId) {
      setMineId(selectedMineId);
    }
  }, [selectedMineId]);

  const friendlyError = (e) => {
    const msg = e?.message || '';
    if (msg.includes('not found in the dataset') || msg.includes('Mine ID not found')) {
      return 'Mine ID not found in the dataset.';
    }
    if (msg.includes('No prediction data')) {
      return 'No prediction data is available for this mine.';
    }
    if (msg.includes('Cannot reach the server')) {
      return 'Cannot reach the server. Please check that the backend is running.';
    }
    return 'Prediction failed. Please check the Mine ID and try again.';
  };

  const predict = async () => {
    const id = mineId.trim();
    if (!id) return;
    if (isNaN(parseInt(id))) {
      setError('Please enter a valid numeric Mine ID.');
      return;
    }
    setLoading(true); setError(''); setResult(null); setShapResult(null);
    try {
      const data = await fetchAPI(`/predict/${parseInt(id)}?model_name=${model}`);
      setResult(data);

      // Share the Mine ID and its forecast year with the app (What-If years are forecast years)
      if (onMineSelected) {
        onMineSelected(String(parseInt(id)), String(data.forecast_year || ''));
      }

      // Auto-load SHAP explanation after prediction (non-critical)
      setShapLoading(true);
      try {
        const shap = await fetchAPI(`/shap/local/${parseInt(id)}?model_name=random_forest`);
        setShapResult(shap);
      } catch {
        // SHAP failure is non-critical; the risk result still shows.
      } finally {
        setShapLoading(false);
      }
    } catch (e) {
      setError(friendlyError(e));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <div className="page-header">
        <h2>Risk Forecast</h2>
        <p>ML-based risk classification for coal mines in the MSHA dataset — Dataset coverage: 2000–2025 · Training period: 2003–2020 · Temporal validation: 2021–2024</p>
      </div>

      <div className="card" style={{ marginBottom: 24 }}>
        <div className="card-header">
          <div className="card-title"><Shield size={16} /> Predict Risk for Mine</div>
        </div>
        <div style={{ display: 'flex', gap: 12, alignItems: 'flex-end', flexWrap: 'wrap' }}>
          <div style={{ flex: 1, minWidth: 200 }}>
            <label style={{ fontSize: 12, color: 'var(--text-muted)', display: 'block', marginBottom: 6 }}>Mine ID</label>
            <input className="search-input" style={{ paddingLeft: 14 }}
              placeholder="Enter a Mine ID from the Mine Data page..."
              value={mineId}
              onChange={e => { setMineId(e.target.value); setError(''); setResult(null); }}
              onKeyDown={e => e.key === 'Enter' && predict()} />
          </div>
          <button className="btn btn-primary" onClick={predict} disabled={loading} style={{ height: 40 }}>
            {loading ? 'Predicting...' : 'Predict Risk'}
          </button>
        </div>
        {error && (
          <div style={{ color: 'var(--accent-red)', fontSize: 13, marginTop: 12, padding: '8px 12px',
            background: 'rgba(239,68,68,0.08)', borderRadius: 6 }}>
            {error}
          </div>
        )}
        <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 12 }}>
          Enter any Mine ID from the Mine Data page. The model uses data up to the mine's last recorded year
          and forecasts its risk level for the following year.
          After predicting, the same Mine ID will be pre-filled in What-If Analysis.
        </div>
      </div>

      {/* Result */}
      {result && (
        <>
          <div className="charts-grid">
            <div className="card">
              <div className="card-header"><div className="card-title">🎯 Next-Year Risk Forecast</div></div>
              <div style={{ textAlign: 'center', padding: '20px 0' }}>
                <div style={{ fontSize: 14, color: 'var(--text-muted)', marginBottom: 8 }}>
                  {result.mine_name} (ID: {result.mine_id})
                </div>
                <div style={{ fontSize: 48, fontWeight: 800, color: RISK_COLORS[result.predicted_risk], letterSpacing: -1 }}>
                  {result.predicted_risk}
                </div>
                <div style={{ fontSize: 13, color: 'var(--text-secondary)', marginTop: 4 }}>
                  Forecast Risk Level for {result.forecast_year} · Random Forest model
                </div>
                <div style={{ marginTop: 8, display: 'inline-block', padding: '4px 12px',
                  background: 'rgba(59,130,246,0.10)', borderRadius: 20, fontSize: 12, color: 'var(--accent-blue)' }}>
                  Data through {result.last_data_year} → forecast for {result.forecast_year}
                </div>
              </div>

              {/* Risk Meter */}
              <div className="risk-meter">
                <div className={`risk-segment ${result.predicted_risk === 'Low' ? 'active-low' : ''}`} />
                <div className={`risk-segment ${result.predicted_risk === 'Medium' ? 'active-medium' : ''}`} />
                <div className={`risk-segment ${result.predicted_risk === 'High' ? 'active-high' : ''}`} />
              </div>

              {/* Probabilities */}
              <div style={{ marginTop: 20 }}>
                <div style={{ fontSize: 12, color: 'var(--text-muted)', marginBottom: 8 }}>Model confidence (probability per class)</div>
                {Object.entries(result.probabilities).map(([label, prob]) => (
                  <div key={label} className="prob-bar-container">
                    <div className="prob-bar-label">
                      <span style={{ color: RISK_COLORS[label], fontWeight: 500 }}>{label}</span>
                      <span style={{ fontWeight: 600 }}>{(prob * 100).toFixed(1)}%</span>
                    </div>
                    <div className="prob-bar-track">
                      <div className="prob-bar-fill" style={{ width: `${prob * 100}%`, background: RISK_COLORS[label] }} />
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div className="card">
              <div className="card-header">
                <div className="card-title">📊 Key Statistics (Last Data Year: {result.last_data_year})</div>
              </div>
              <div style={{ display: 'grid', gap: 16, padding: '12px 0' }}>
                {Object.entries(result.key_stats).map(([key, val]) => (
                  <div key={key} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '8px 0', borderBottom: '1px solid var(--border)' }}>
                    <span style={{ fontSize: 13, color: 'var(--text-secondary)' }}>{key.replace(/_/g, ' ')}</span>
                    <span style={{ fontSize: 15, fontWeight: 600 }}>{typeof val === 'number' ? val.toLocaleString() : val}</span>
                  </div>
                ))}
              </div>
              <div style={{ marginTop: 16, padding: 12, background: 'rgba(59,130,246,0.08)', borderRadius: 8, fontSize: 12, color: 'var(--text-secondary)' }}>
                ℹ️ This is a one-year-ahead forecast based on historical MSHA data up to {result.last_data_year} — not real-time data. It is designed to support, not replace, expert safety assessment.
              </div>
            </div>
          </div>

          {/* SHAP Explanation */}
          <div className="card" style={{ marginTop: 16 }}>
            <div className="card-header"><div className="card-title">🔍 SHAP Explanation — Why did the model predict this?</div></div>
            {shapLoading && <div className="loading"><div className="loading-spinner"></div>Computing SHAP values...</div>}
            {shapResult && (() => {
              const exp = shapResult.explanation;
              const increasing = exp.top_risk_increasing_factors || [];
              const decreasing = exp.top_risk_decreasing_factors || [];
              return (
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24, padding: '8px 0' }}>
                  <div>
                    <div style={{ fontSize: 13, fontWeight: 600, color: '#dc2626', marginBottom: 10 }}>↑ Risk-Increasing Factors</div>
                    {increasing.slice(0, 6).map(f => (
                      <div key={f.feature} style={{ display: 'flex', justifyContent: 'space-between', padding: '7px 0', borderBottom: '1px solid var(--border)', fontSize: 13 }}>
                        <span style={{ color: 'var(--text-secondary)' }} title={f.feature}>{featureLabel(f.feature)}</span>
                        <span style={{ fontWeight: 600, color: '#dc2626' }}>+{f.contribution.toFixed(4)}</span>
                      </div>
                    ))}
                  </div>
                  <div>
                    <div style={{ fontSize: 13, fontWeight: 600, color: '#16a34a', marginBottom: 10 }}>↓ Risk-Decreasing Factors</div>
                    {decreasing.slice(0, 6).map(f => (
                      <div key={f.feature} style={{ display: 'flex', justifyContent: 'space-between', padding: '7px 0', borderBottom: '1px solid var(--border)', fontSize: 13 }}>
                        <span style={{ color: 'var(--text-secondary)' }} title={f.feature}>{featureLabel(f.feature)}</span>
                        <span style={{ fontWeight: 600, color: '#16a34a' }}>{f.contribution.toFixed(4)}</span>
                      </div>
                    ))}
                  </div>
                </div>
              );
            })()}
            {!shapLoading && !shapResult && (
              <div style={{ fontSize: 13, color: 'var(--text-muted)', padding: '12px 0' }}>SHAP explanation is not available for this mine.</div>
            )}
          </div>
        </>
      )}
    </div>
  );
}
