import { useState, useEffect } from 'react';
import { fetchAPI } from '../api';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, AreaChart, Area, Legend } from 'recharts';

const TT = { background: '#fff', border: '1px solid #e2e8f0', borderRadius: 6, fontSize: 12 };

export default function Trends({ selectedMineId }) {
  const [globalTrends, setGlobalTrends] = useState([]);
  const [mineTrends, setMineTrends] = useState(null);
  const [loading, setLoading] = useState(true);
  const [viewMode, setViewMode] = useState(selectedMineId ? 'mine' : 'global');

  // Load global trends
  useEffect(() => {
    fetchAPI('/trends/yearly').then(d => setGlobalTrends(d.trends)).catch(console.error).finally(() => setLoading(false));
  }, []);

  // Load mine-specific trends when mine is selected
  useEffect(() => {
    if (selectedMineId) {
      setViewMode('mine');
      fetchAPI(`/trends/mine/${selectedMineId}`)
        .then(setMineTrends)
        .catch(() => setMineTrends(null));
    }
  }, [selectedMineId]);

  if (loading) return <div className="loading"><div className="loading-spinner"></div>Loading trends...</div>;

  const trends = viewMode === 'mine' && mineTrends?.history ? mineTrends.history : globalTrends;
  const mineName = mineTrends?.mine?.mine_name || `Mine ${selectedMineId}`;
  const isMineView = viewMode === 'mine' && mineTrends?.history;

  const first = trends[0];
  const last = trends.length > 1 ? trends[trends.length - 1] : first;

  return (
    <div>
      <div className="page-header">
        <h2>{isMineView ? `${mineName} — Safety Trends` : 'Historical Mine Safety Trends'}</h2>
        <p>{isMineView
          ? `Year-by-year safety data for Mine ID ${selectedMineId}`
          : `Temporal analysis of coal mine safety patterns — Dataset coverage: ${first?.cal_yr}–2025`}
        </p>
      </div>

      {/* View toggle when mine is selected */}
      {selectedMineId && mineTrends && (
        <div style={{ display: 'flex', gap: 8, marginBottom: 20 }}>
          <button className={`btn ${viewMode === 'mine' ? 'btn-primary' : 'btn-outline'}`}
            onClick={() => setViewMode('mine')} style={{ fontSize: 12, padding: '6px 16px' }}>
            Mine {selectedMineId}
          </button>
          <button className={`btn ${viewMode === 'global' ? 'btn-primary' : 'btn-outline'}`}
            onClick={() => setViewMode('global')} style={{ fontSize: 12, padding: '6px 16px' }}>
            All Mines (National)
          </button>
        </div>
      )}

      {!selectedMineId && (
        <div style={{ marginBottom: 20, padding: '10px 16px', background: 'rgba(37,99,235,0.06)',
          borderRadius: 8, fontSize: 13, color: 'var(--text-secondary)', border: '1px solid rgba(37,99,235,0.15)' }}>
          💡 Select a mine on the <strong>Risk Forecast</strong> page to see mine-specific trends here.
        </div>
      )}

      {first && last && (
        <div className="stats-grid">
          {isMineView ? (
            <>
              <div className="stat-card blue">
                <div className="stat-label">Total Accidents ({first.cal_yr}–{last.cal_yr})</div>
                <div className="stat-value">{trends.reduce((s, t) => s + (t.total_accidents || 0), 0).toLocaleString()}</div>
                <div className="stat-sub">Across {trends.length} recorded years</div>
              </div>
              <div className="stat-card amber">
                <div className="stat-label">Latest Risk ({last.cal_yr})</div>
                <div className="stat-value">{last.risk_label || 'N/A'}</div>
                <div className="stat-sub">Model-assigned risk category</div>
              </div>
              <div className={`stat-card ${(last.total_violations || 0) > (first.total_violations || 0) ? 'red' : 'green'}`}>
                <div className="stat-label">Violations ({last.cal_yr})</div>
                <div className="stat-value">{(last.total_violations || 0).toLocaleString()}</div>
                <div className="stat-sub">S&S: {(last.ss_violations || 0).toLocaleString()}</div>
              </div>
            </>
          ) : (
            <>
              <div className={`stat-card ${((last.total_accidents - first.total_accidents) / first.total_accidents) < 0 ? 'green' : 'red'}`}>
                <div className="stat-label">Accident Change ({first.cal_yr} → {last.cal_yr})</div>
                <div className="stat-value">{((last.total_accidents - first.total_accidents) / first.total_accidents * 100).toFixed(0)}%</div>
                <div className="stat-sub">Change over dataset period</div>
              </div>
              <div className="stat-card blue">
                <div className="stat-label">Active Mines ({last.cal_yr})</div>
                <div className="stat-value">{last.active_mines?.toLocaleString()}</div>
                <div className="stat-sub">Down from {first.active_mines?.toLocaleString()} in {first.cal_yr}</div>
              </div>
              <div className="stat-card amber">
                <div className="stat-label">Accident Rate ({last.cal_yr})</div>
                <div className="stat-value">{last.avg_accident_rate?.toFixed(1)}</div>
                <div className="stat-sub">per 200K employee hours</div>
              </div>
            </>
          )}
        </div>
      )}

      <div className="charts-grid">
        <div className="chart-card full-width">
          <div className="card-header"><div className="card-title">Accidents and Fatalities Over Time</div></div>
          <ResponsiveContainer width="100%" height={320}>
            <LineChart data={trends}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="cal_yr" stroke="#94a3b8" fontSize={11} />
              <YAxis stroke="#94a3b8" fontSize={11} />
              <Tooltip contentStyle={TT} />
              <Legend />
              <Line type="monotone" dataKey="total_accidents" name="Accidents" stroke="#2563eb" strokeWidth={2} dot={{ r: 3 }} />
              <Line type="monotone" dataKey="fatalities" name="Fatalities" stroke="#dc2626" strokeWidth={2} dot={{ r: 3 }} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <div className="card-header"><div className="card-title">Violations Over Time</div></div>
          <ResponsiveContainer width="100%" height={260}>
            <LineChart data={trends}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="cal_yr" stroke="#94a3b8" fontSize={11} />
              <YAxis stroke="#94a3b8" fontSize={11} />
              <Tooltip contentStyle={TT} />
              <Legend />
              <Line type="monotone" dataKey="total_violations" name="Total Violations" stroke="#7c3aed" strokeWidth={2} dot={false} />
              <Line type="monotone" dataKey="ss_violations" name="S&S Violations" stroke="#dc2626" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <div className="card-header"><div className="card-title">{isMineView ? 'Inspections Over Time' : 'Active Mines Over Time'}</div></div>
          <ResponsiveContainer width="100%" height={260}>
            <AreaChart data={trends}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="cal_yr" stroke="#94a3b8" fontSize={11} />
              <YAxis stroke="#94a3b8" fontSize={11} />
              <Tooltip contentStyle={TT} />
              <Area type="monotone" dataKey={isMineView ? 'total_inspections' : 'active_mines'}
                name={isMineView ? 'Inspections' : 'Active Mines'}
                stroke="#475569" fill="#f1f5f9" strokeWidth={2} />
            </AreaChart>
          </ResponsiveContainer>
        </div>

        {!isMineView && (
          <div className="chart-card full-width">
            <div className="card-header"><div className="card-title">High-Risk vs Low-Risk Mine Distribution Over Time</div></div>
            <ResponsiveContainer width="100%" height={260}>
              <AreaChart data={trends}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="cal_yr" stroke="#94a3b8" fontSize={11} />
                <YAxis stroke="#94a3b8" fontSize={11} />
                <Tooltip contentStyle={TT} />
                <Legend />
                <Area type="monotone" dataKey="low_risk_mines" name="Low Risk" stroke="#16a34a" fill="rgba(22,163,74,0.08)" strokeWidth={2} />
                <Area type="monotone" dataKey="high_risk_mines" name="High Risk" stroke="#dc2626" fill="rgba(220,38,38,0.08)" strokeWidth={2} />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        )}
      </div>

      <div style={{ marginTop: 16, padding: '12px 16px', background: 'rgba(100,100,100,0.06)', borderRadius: 8, fontSize: 13, color: 'var(--text-secondary)', border: '1px solid var(--border)' }}>
        ℹ️ {isMineView
          ? `Showing historical data for Mine ${selectedMineId}. Switch to "All Mines" for the national overview.`
          : 'All charts show historical records from the MSHA dataset. Training: 2003–2020 · Validation: 2021–2024.'}
      </div>
    </div>
  );
}
