import { useState, useEffect, useRef } from 'react';
import { fetchAPI, postAPI } from '../api';
import { featureLabel } from '../featureLabels';
import { FlaskConical, SlidersHorizontal, Code, Play, RotateCcw } from 'lucide-react';

const RISK_COLORS = { Low: 'var(--risk-low)', Medium: 'var(--risk-medium)', High: 'var(--risk-high)' };

// multiplier: true  → scenario value = baseline × factor
// multiplier: false → scenario value is set to factor (absolute)
const SCENARIO_PRESETS = [
  {
    name: 'Double Violations',
    description: 'Prior-year violations × 2. Tests model sensitivity to rising citation rate.',
    changes: { lag1_total_violations: 2.0, lag1_ss_violations: 2.0 },
    multiplier: true,
  },
  {
    name: 'Halve Workforce Hours',
    description: 'Employee hours × 0.5. Tests effect of reduced workforce exposure.',
    changes: { total_employee_hours: 0.5, total_employees: 0.5 },
    multiplier: true,
  },
  {
    name: 'Double Inspections',
    description: 'Prior-year inspections × 2. Tests effect of increased regulatory oversight.',
    changes: { lag1_total_inspections: 2.0 },
    multiplier: true,
  },
  {
    name: 'Prior Year Fatality',
    description: 'Sets fatalities (last year) to 1. Tests model response to a recorded fatality in the prior year.',
    changes: { lag1_fatalities: 1 },
    multiplier: false,
  },
];

// sharedMineId  — Mine ID pre-filled from Risk Forecast (or '' if none)
// sharedYear    — Year used by Risk Forecast (or '' if none)
// onMineChanged — callback to keep shared state in sync when user edits here
export default function WhatIf({ sharedMineId = '', sharedYear = '', onMineChanged }) {
  const [mineId, setMineId] = useState(sharedMineId);
  const [availableYears, setAvailableYears] = useState([]);
  const [calYr, setCalYr] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [yearsLoading, setYearsLoading] = useState(false);
  const [error, setError] = useState('');
  const [customChanges, setCustomChanges] = useState('');
  const [baselineFeatures, setBaselineFeatures] = useState(null);
  const [inputMode, setInputMode] = useState('form'); // 'form' | 'json'
  const [formInputs, setFormInputs] = useState({
    lag1_total_violations: '',
    lag1_ss_violations: '',
    lag1_total_inspections: '',
    lag1_total_accidents: '',
    lag1_fatalities: '',
  });

  // Track which Mine ID we last fetched years for
  const loadedForRef = useRef('');

  const friendlyError = (e, fallback) => {
    const msg = e?.message || '';
    if (msg.includes('Mine ID not found') || msg.includes('not found in the dataset')) {
      return 'Mine ID not found in the dataset.';
    }
    if (msg.includes('No prediction data') || msg.includes('No data available')) {
      return 'No prediction data is available for this mine.';
    }
    if (msg.includes('not in the dataset for mine')) {
      return msg; // already user-friendly from backend
    }
    if (msg.includes('Cannot reach the server')) {
      return 'Cannot reach the server. Please check that the backend is running.';
    }
    return fallback || msg || 'Something went wrong. Please try again.';
  };

  // Core year loader — always strict, never falls back silently.
  const loadYears = async (id, preferredYear) => {
    const trimmed = String(id || '').trim();
    const parsed = parseInt(trimmed);
    if (!trimmed || isNaN(parsed)) return;

    // If already loaded for this mine, just ensure preferredYear is selected if available
    if (loadedForRef.current === String(parsed)) {
      if (preferredYear) {
        setAvailableYears(prev => {
          if (prev.includes(Number(preferredYear))) {
            setCalYr(String(preferredYear));
          }
          return prev;
        });
      }
      return;
    }

    setYearsLoading(true);
    setAvailableYears([]);
    setCalYr('');
    setResult(null);
    setError('');
    loadedForRef.current = String(parsed);

    try {
      const data = await fetchAPI(`/whatif/years/${parsed}`);
      const years = data.years || [];
      setAvailableYears(years);
      if (years.length > 0) {
        if (preferredYear && years.includes(Number(preferredYear))) {
          setCalYr(String(preferredYear));
        } else {
          // Default to latest available historical year
          setCalYr(String(years[0]));
        }
      }
    } catch (e) {
      loadedForRef.current = ''; // allow retry
      setError(friendlyError(e, 'Mine ID not found in the dataset.'));
      setAvailableYears([]);
    } finally {
      setYearsLoading(false);
    }
  };

  // Sync with shared state from Risk Forecast or localStorage
  // Auto-fetch baseline features when mine and year are selected
  useEffect(() => {
    if (mineId && calYr) {
      fetchAPI(`/whatif/features/${mineId}?cal_yr=${calYr}`)
        .then(data => {
          if (data && data.features) {
            const f = data.features;
            setBaselineFeatures(f);
            // Pre-fill form with actual mine baseline values so user can edit from real numbers
            setFormInputs({
              lag1_total_violations: f.lag1_total_violations != null ? String(f.lag1_total_violations) : '',
              lag1_ss_violations: f.lag1_ss_violations != null ? String(f.lag1_ss_violations) : '',
              lag1_total_inspections: f.lag1_total_inspections != null ? String(f.lag1_total_inspections) : '',
              lag1_total_accidents: f.lag1_total_accidents != null ? String(f.lag1_total_accidents) : '',
              lag1_fatalities: f.lag1_fatalities != null ? String(f.lag1_fatalities) : '',
            });
          }
        })
        .catch(() => setBaselineFeatures(null));
    } else {
      setBaselineFeatures(null);
    }
  }, [mineId, calYr]);

  useEffect(() => {
    if (sharedMineId) {
      setMineId(sharedMineId);
      loadYears(sharedMineId, sharedYear);
    }
  }, [sharedMineId, sharedYear]);

  // Debounced auto-fetch for manual input in What-If
  useEffect(() => {
    const trimmed = mineId.trim();
    if (!trimmed) {
      setAvailableYears([]);
      setCalYr('');
      setError('');
      loadedForRef.current = '';
      if (onMineChanged) onMineChanged('', '');
      return;
    }

    const parsed = parseInt(trimmed);
    if (isNaN(parsed) || trimmed.length < 5) return;
    if (loadedForRef.current === String(parsed)) return;

    const timer = setTimeout(() => {
      loadYears(trimmed, sharedYear);
      if (onMineChanged) onMineChanged(trimmed, calYr);
    }, 450);

    return () => clearTimeout(timer);
  }, [mineId]); // eslint-disable-line react-hooks/exhaustive-deps

  const handleMineIdChange = (val) => {
    setMineId(val);
    setResult(null);
    setError('');
  };

  const handleManualBlurOrEnter = () => {
    const trimmed = mineId.trim();
    if (trimmed && !isNaN(parseInt(trimmed))) {
      loadYears(trimmed, sharedYear);
      if (onMineChanged) onMineChanged(trimmed, calYr);
    }
  };

  // Core scenario runner — always uses the exact calYr from the dropdown.
  const runScenario = async (changes) => {
    if (!mineId || !calYr) {
      setError('Enter a Mine ID and select a year first.');
      return;
    }
    setLoading(true); setError(''); setResult(null);
    try {
      const data = await postAPI('/whatif', {
        mine_id: parseInt(mineId),
        cal_yr: parseInt(calYr),
        changes,
        model_name: 'random_forest',
      });
      setResult(data);
    } catch (e) {
      setError(friendlyError(e, 'Scenario failed. Please check that the mine and year exist in the dataset.'));
    } finally {
      setLoading(false);
    }
  };

  // Preset handler — fetches real baseline features for the exact mine-year, then applies multipliers.
  const runPreset = async (preset) => {
    if (!mineId || !calYr) {
      setError('Enter a Mine ID and select a year first.');
      return;
    }
    setLoading(true); setError(''); setResult(null);
    try {
      const baselineData = await fetchAPI(`/whatif/features/${mineId}?cal_yr=${calYr}`);
      const feats = baselineData.features || {};
      const actualYear = baselineData.cal_yr;

      const changes = {};
      for (const [key, factor] of Object.entries(preset.changes)) {
        if (preset.multiplier) {
          const currentVal = feats[key] ?? 0;
          changes[key] = parseFloat((currentVal * factor).toFixed(4));
        } else {
          changes[key] = factor;
        }
      }

      const data = await postAPI('/whatif', {
        mine_id: parseInt(mineId),
        cal_yr: parseInt(actualYear),
        changes,
        model_name: 'random_forest',
      });
      setResult(data);
    } catch (e) {
      setError(friendlyError(e, 'Preset scenario failed. Please try again.'));
    } finally {
      setLoading(false);
    }
  };

  const runCustom = () => {
    try {
      const changes = JSON.parse(customChanges);
      runScenario(changes);
    } catch {
      setError('Invalid JSON. Example: {"lag1_total_violations": 80}');
    }
  };

  const runFormSimulation = () => {
    const changes = {};
    for (const [key, val] of Object.entries(formInputs)) {
      if (val !== '' && val !== null && val !== undefined) {
        const num = parseFloat(val);
        if (!isNaN(num)) {
          // Only include if it differs from the baseline
          const base = baselineFeatures ? (baselineFeatures[key] ?? 0) : null;
          if (base === null || Math.abs(num - base) > 0.0001) {
            changes[key] = num;
          }
        }
      }
    }
    if (Object.keys(changes).length === 0) {
      setError('Change at least one value from its baseline to run a scenario.');
      return;
    }
    runScenario(changes);
  };

  const applyFormModifier = (key, modifierFn) => {
    const base = baselineFeatures ? (baselineFeatures[key] ?? 0) : 0;
    const newVal = modifierFn(base);
    setFormInputs(prev => ({ ...prev, [key]: String(newVal) }));
  };

  const resetForm = () => {
    setFormInputs({
      lag1_total_violations: '',
      lag1_ss_violations: '',
      lag1_total_inspections: '',
      lag1_total_accidents: '',
      lag1_fatalities: '',
    });
    setCustomChanges('');
  };

  const yearRangeLabel = () => {
    if (availableYears.length === 1) return `1 forecast year available for this mine (${availableYears[0]})`;
    if (availableYears.length > 1) {
      const min = availableYears[availableYears.length - 1];
      const max = availableYears[0];
      return `${availableYears.length} forecast years available for this mine (${min}–${max}); each uses data through the previous year`;
    }
    return null;
  };

  return (
    <div>
      <div className="page-header">
        <h2>What-If Analysis</h2>
        <p>Modify historical mine features and observe how the model's risk forecast changes. Results are hypothetical model scenarios, not causal effects.</p>
      </div>

      <div className="card" style={{ marginBottom: 24 }}>
        <div className="card-header">
          <div className="card-title"><FlaskConical size={16} /> Scenario Setup</div>
        </div>

        <div style={{ display: 'flex', gap: 12, alignItems: 'flex-end', flexWrap: 'wrap' }}>
          <div style={{ flex: 1, minWidth: 180 }}>
            <label style={{ fontSize: 12, color: 'var(--text-muted)', display: 'block', marginBottom: 6 }}>Mine ID</label>
            <input
              className="search-input"
              style={{ paddingLeft: 14 }}
              placeholder="Enter Mine ID from Mine Data page..."
              value={mineId}
              onChange={e => handleMineIdChange(e.target.value)}
              onBlur={handleManualBlurOrEnter}
              onKeyDown={e => e.key === 'Enter' && handleManualBlurOrEnter()} />
          </div>
          <div>
            <label style={{ fontSize: 12, color: 'var(--text-muted)', display: 'block', marginBottom: 6 }}>
              Forecast year {yearsLoading && <span style={{ color: 'var(--text-muted)' }}>loading...</span>}
            </label>
            <select
              value={calYr}
              onChange={e => {
                const yr = e.target.value;
                setCalYr(yr);
                setResult(null);
                if (onMineChanged) onMineChanged(mineId, yr);
              }}
              disabled={availableYears.length === 0}
              style={{ minWidth: 100 }}>
              {availableYears.length === 0
                ? <option value="">— enter Mine ID first —</option>
                : availableYears.map(y => <option key={y} value={y}>{y} (data through {y - 1})</option>)
              }
            </select>
          </div>
        </div>

        {/* Year availability info — shown for all mines including 1-year mines */}
        {availableYears.length > 0 && (
          <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 10,
            padding: '6px 10px', background: 'rgba(59,130,246,0.07)', borderRadius: 5, display: 'inline-block' }}>
            {yearRangeLabel()}
          </div>
        )}

        {error && (
          <div style={{ color: 'var(--accent-red)', fontSize: 13, marginTop: 12, padding: '8px 12px',
            background: 'rgba(239,68,68,0.08)', borderRadius: 6 }}>
            {error}
          </div>
        )}

        <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 12 }}>
          Enter any Mine ID from the Mine Data page. The dropdown lists forecast years for that mine; the newest is the next-year forecast.
        </div>

        {/* Quick Presets — available for all mines, including 1-year mines */}
        {availableYears.length > 0 && calYr && (
          <div style={{ marginTop: 20 }}>
            <div style={{ fontSize: 12, color: 'var(--text-muted)', marginBottom: 10, fontWeight: 600 }}>
              Quick Scenarios — each uses mine {mineId}'s actual {calYr} data as baseline
            </div>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 10 }}>
              {SCENARIO_PRESETS.map((preset, i) => (
                <button
                  key={i}
                  className="btn btn-outline"
                  onClick={() => runPreset(preset)}
                  disabled={loading || !calYr}
                  style={{ flexDirection: 'column', alignItems: 'flex-start', padding: '12px 14px',
                    textAlign: 'left', height: 'auto', opacity: loading ? 0.6 : 1 }}>
                  <span style={{ fontSize: 13, fontWeight: 600 }}>{preset.name}</span>
                  <span style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 4, lineHeight: 1.4 }}>
                    {preset.description}
                  </span>
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Custom Scenario Builder */}
        {availableYears.length > 0 && calYr && (
          <div style={{ marginTop: 24, paddingTop: 18, borderTop: '1px solid var(--border)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, flexWrap: 'wrap', gap: 8 }}>
              <div>
                <div style={{ fontSize: 13, fontWeight: 700, color: 'var(--text-primary)' }}>
                  Custom Scenario — Modify Safety Parameters
                </div>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 2 }}>
                  Adjust numbers below to test how the model forecasts risk under different safety scenarios.
                </div>
              </div>
              <div style={{ display: 'flex', gap: 6, background: 'var(--bg-secondary)', padding: 3, borderRadius: 6 }}>
                <button
                  type="button"
                  onClick={() => setInputMode('form')}
                  style={{
                    padding: '4px 10px',
                    fontSize: 11,
                    fontWeight: 600,
                    borderRadius: 4,
                    border: 'none',
                    cursor: 'pointer',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 5,
                    background: inputMode === 'form' ? 'var(--accent-blue)' : 'transparent',
                    color: inputMode === 'form' ? '#fff' : 'var(--text-muted)',
                  }}
                >
                  <SlidersHorizontal size={12} /> Form Inputs
                </button>
                <button
                  type="button"
                  onClick={() => setInputMode('json')}
                  style={{
                    padding: '4px 10px',
                    fontSize: 11,
                    fontWeight: 600,
                    borderRadius: 4,
                    border: 'none',
                    cursor: 'pointer',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 5,
                    background: inputMode === 'json' ? 'var(--accent-blue)' : 'transparent',
                    color: inputMode === 'json' ? '#fff' : 'var(--text-muted)',
                  }}
                >
                  <Code size={12} /> Advanced JSON
                </button>
              </div>
            </div>

            {inputMode === 'form' ? (
              <div>
                {/* Quick adjustment pills */}
                <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginBottom: 14 }}>
                  <span style={{ fontSize: 11, color: 'var(--text-muted)', alignSelf: 'center', marginRight: 4 }}>
                    Quick Adjustments:
                  </span>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto' }}
                    onClick={() => applyFormModifier('lag1_total_violations', b => Math.round(b + 50))}
                  >
                    +50 Violations
                  </button>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto' }}
                    onClick={() => {
                      setFormInputs(prev => ({ ...prev, lag1_total_violations: '0', lag1_ss_violations: '0' }));
                    }}
                  >
                    Zero Violations
                  </button>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto' }}
                    onClick={() => applyFormModifier('lag1_total_accidents', b => Math.round(b + 5))}
                  >
                    +5 Accidents
                  </button>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto' }}
                    onClick={() => setFormInputs(prev => ({ ...prev, lag1_fatalities: '1' }))}
                  >
                    +1 Fatality
                  </button>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto' }}
                    onClick={() => applyFormModifier('lag1_total_inspections', b => Math.round(b * 2))}
                  >
                    Double Inspections
                  </button>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto', color: 'var(--accent-red)' }}
                    onClick={resetForm}
                  >
                    <RotateCcw size={11} style={{ marginRight: 3 }} /> Reset
                  </button>
                </div>

                {/* Grid of form inputs */}
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(170px, 1fr))', gap: 12, marginBottom: 16 }}>
                  <div>
                    <label style={{ fontSize: 12, fontWeight: 600, display: 'block', marginBottom: 2 }}>
                      Total Violations
                    </label>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', marginBottom: 4 }}>
                      Actual {calYr} value shown — edit to simulate a different scenario
                    </div>
                    <input
                      type="number"
                      className="search-input"
                      style={{ paddingLeft: 10, width: '100%' }}
                      placeholder={baselineFeatures ? String(baselineFeatures.lag1_total_violations ?? 0) : 'e.g. 80'}
                      value={formInputs.lag1_total_violations}
                      onChange={e => setFormInputs(prev => ({ ...prev, lag1_total_violations: e.target.value }))}
                      onKeyDown={e => e.key === 'Enter' && runFormSimulation()}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 600, display: 'block', marginBottom: 2 }}>
                      S&S Violations
                    </label>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', marginBottom: 4 }}>
                      Actual {calYr} value shown — edit to simulate
                    </div>
                    <input
                      type="number"
                      className="search-input"
                      style={{ paddingLeft: 10, width: '100%' }}
                      placeholder={baselineFeatures ? String(baselineFeatures.lag1_ss_violations ?? 0) : 'e.g. 20'}
                      value={formInputs.lag1_ss_violations}
                      onChange={e => setFormInputs(prev => ({ ...prev, lag1_ss_violations: e.target.value }))}
                      onKeyDown={e => e.key === 'Enter' && runFormSimulation()}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 600, display: 'block', marginBottom: 2 }}>
                      Total Inspections
                    </label>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', marginBottom: 4 }}>
                      Actual {calYr} value shown — edit to simulate
                    </div>
                    <input
                      type="number"
                      className="search-input"
                      style={{ paddingLeft: 10, width: '100%' }}
                      placeholder={baselineFeatures ? String(baselineFeatures.lag1_total_inspections ?? 0) : 'e.g. 15'}
                      value={formInputs.lag1_total_inspections}
                      onChange={e => setFormInputs(prev => ({ ...prev, lag1_total_inspections: e.target.value }))}
                      onKeyDown={e => e.key === 'Enter' && runFormSimulation()}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 600, display: 'block', marginBottom: 2 }}>
                      Total Accidents
                    </label>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', marginBottom: 4 }}>
                      Actual {calYr} value shown — edit to simulate
                    </div>
                    <input
                      type="number"
                      className="search-input"
                      style={{ paddingLeft: 10, width: '100%' }}
                      placeholder={baselineFeatures ? String(baselineFeatures.lag1_total_accidents ?? 0) : 'e.g. 2'}
                      value={formInputs.lag1_total_accidents}
                      onChange={e => setFormInputs(prev => ({ ...prev, lag1_total_accidents: e.target.value }))}
                      onKeyDown={e => e.key === 'Enter' && runFormSimulation()}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 600, display: 'block', marginBottom: 2 }}>
                      Fatalities
                    </label>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', marginBottom: 4 }}>
                      Actual {calYr} value shown — edit to simulate
                    </div>
                    <input
                      type="number"
                      className="search-input"
                      style={{ paddingLeft: 10, width: '100%' }}
                      placeholder={baselineFeatures ? String(baselineFeatures.lag1_fatalities ?? 0) : 'e.g. 1'}
                      value={formInputs.lag1_fatalities}
                      onChange={e => setFormInputs(prev => ({ ...prev, lag1_fatalities: e.target.value }))}
                      onKeyDown={e => e.key === 'Enter' && runFormSimulation()}
                    />
                  </div>
                </div>

                <div style={{ display: 'flex', gap: 10, alignItems: 'center' }}>
                  <button
                    className="btn btn-primary"
                    onClick={runFormSimulation}
                    disabled={loading || !calYr}
                    style={{ display: 'flex', alignItems: 'center', gap: 6, padding: '8px 18px' }}
                  >
                    <Play size={14} />
                    {loading ? 'Simulating...' : 'Run Simulation'}
                  </button>
                  <span style={{ fontSize: 11, color: 'var(--text-muted)' }}>
                    Only values <em>changed</em> from the pre-filled baseline are sent to the model.
                  </span>
                </div>
              </div>
            ) : (
              <div>
                <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginBottom: 10 }}>
                  <span style={{ fontSize: 11, color: 'var(--text-muted)', alignSelf: 'center', marginRight: 4 }}>
                    Quick JSON Samples (Click to load):
                  </span>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto', fontFamily: 'monospace' }}
                    onClick={() => setCustomChanges('{"lag1_total_violations": 150}')}
                  >
                    {"150 Violations"}
                  </button>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto', fontFamily: 'monospace' }}
                    onClick={() => setCustomChanges('{"lag1_total_accidents": 5}')}
                  >
                    {"5 Accidents"}
                  </button>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto', fontFamily: 'monospace' }}
                    onClick={() => setCustomChanges('{"lag1_fatalities": 1}')}
                  >
                    {"1 Fatality"}
                  </button>
                  <button
                    type="button"
                    className="btn btn-outline"
                    style={{ fontSize: 11, padding: '3px 8px', height: 'auto', fontFamily: 'monospace' }}
                    onClick={() => setCustomChanges('{"lag1_total_violations": 120, "lag1_total_accidents": 3}')}
                  >
                    {"Violations + Accidents"}
                  </button>
                </div>
                <div style={{ display: 'flex', gap: 10 }}>
                  <input
                    className="search-input"
                    style={{ paddingLeft: 14, flex: 1, fontFamily: 'monospace', fontSize: 13 }}
                    placeholder='{"lag1_total_violations": 80, "lag1_total_accidents": 12}'
                    value={customChanges}
                    onChange={e => setCustomChanges(e.target.value)}
                    onKeyDown={e => e.key === 'Enter' && runCustom()}
                  />
                  <button className="btn btn-primary" onClick={runCustom} disabled={loading || !calYr}>
                    {loading ? 'Running...' : 'Run'}
                  </button>
                </div>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 6 }}>
                  Format: JSON object mapping feature names to numerical values.
                </div>
              </div>
            )}
          </div>
        )}
      </div>

      {/* Results */}
      {result && (
        <div className="charts-grid">
          {/* Baseline */}
          <div className="card">
            <div className="card-header">
              <div className="card-title">Baseline Forecast ({result.cal_yr})</div>
            </div>
            <div style={{ textAlign: 'center', padding: '24px 0' }}>
              <div style={{ fontSize: 44, fontWeight: 800, color: RISK_COLORS[result.baseline.predicted_risk] }}>
                {result.baseline.predicted_risk}
              </div>
              <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 8 }}>
                Forecast for {result.cal_yr} using data through {result.cal_yr - 1}
              </div>
            </div>
            <div style={{ marginTop: 8 }}>
              {Object.entries(result.baseline.probabilities).map(([label, prob]) => (
                <div key={label} className="prob-bar-container">
                  <div className="prob-bar-label">
                    <span style={{ color: RISK_COLORS[label] }}>{label}</span>
                    <span>{(prob * 100).toFixed(1)}%</span>
                  </div>
                  <div className="prob-bar-track">
                    <div className="prob-bar-fill" style={{ width: `${prob * 100}%`, background: RISK_COLORS[label] }} />
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Scenario */}
          <div className="card" style={{ border: result.risk_changed ? '1px solid var(--accent-amber)' : undefined }}>
            <div className="card-header">
              <div className="card-title">Scenario (Modified Inputs)</div>
              {result.risk_changed && (
                <span className="badge risk-high" style={{ fontSize: 10, padding: '2px 8px' }}>RISK CHANGED</span>
              )}
            </div>
            <div style={{ textAlign: 'center', padding: '24px 0' }}>
              <div style={{ fontSize: 44, fontWeight: 800, color: RISK_COLORS[result.scenario.predicted_risk] }}>
                {result.scenario.predicted_risk}
              </div>
              <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 8 }}>
                Hypothetical forecast after applying changes (not a causal estimate)
              </div>
            </div>
            <div style={{ marginTop: 8 }}>
              {Object.entries(result.scenario.probabilities).map(([label, prob]) => (
                <div key={label} className="prob-bar-container">
                  <div className="prob-bar-label">
                    <span style={{ color: RISK_COLORS[label] }}>{label}</span>
                    <span>{(prob * 100).toFixed(1)}%</span>
                  </div>
                  <div className="prob-bar-track">
                    <div className="prob-bar-fill" style={{ width: `${prob * 100}%`, background: RISK_COLORS[label] }} />
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Feature Changes Table */}
          <div className="card" style={{ gridColumn: '1 / -1' }}>
            <div className="card-header">
              <div className="card-title">Feature Changes Applied to Model</div>
            </div>
            {result.changed_features?.length > 0 ? (
              <table className="data-table">
                <thead>
                  <tr>
                    <th>Feature</th>
                    <th>Baseline Value</th>
                    <th>Scenario Value</th>
                    <th>Change</th>
                  </tr>
                </thead>
                <tbody>
                  {result.changed_features.map((f, i) => (
                    <tr key={i}>
                      <td style={{ fontWeight: 500 }} title={f.feature}>{featureLabel(f.feature)}</td>
                      <td>{f.baseline_value?.toFixed(3)}</td>
                      <td style={{ color: 'var(--accent-amber)', fontWeight: 600 }}>{f.scenario_value?.toFixed(3)}</td>
                      <td style={{ color: f.scenario_value > f.baseline_value ? 'var(--accent-red)' : 'var(--accent-emerald)' }}>
                        {f.scenario_value > f.baseline_value ? '↑' : '↓'}{' '}
                        {Math.abs(f.scenario_value - f.baseline_value).toFixed(3)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            ) : (
              <div style={{ padding: 20, color: 'var(--text-muted)', textAlign: 'center' }}>
                No changes were applied (scenario values are identical to baseline).
              </div>
            )}
            <div style={{ marginTop: 14, padding: '10px 14px', background: 'rgba(245,158,11,0.07)',
              borderRadius: 6, fontSize: 12, color: 'var(--text-secondary)' }}>
              {result.disclaimer}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
