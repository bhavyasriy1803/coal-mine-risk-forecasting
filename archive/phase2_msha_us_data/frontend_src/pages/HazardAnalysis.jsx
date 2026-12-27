import { useState, useEffect } from 'react';
import { fetchAPI } from '../api';
import { BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';

const TT = { background: '#fff', border: '1px solid #e2e8f0', borderRadius: 6, fontSize: 12 };
const COLORS = ['#2563eb', '#dc2626', '#d97706', '#16a34a', '#7c3aed', '#0891b2', '#c2410c', '#4f46e5', '#64748b'];

const HAZARD_LABELS = {
  ground_roof_failure: 'Roof / Ground Failure',
  machinery_transport: 'Machinery / Transport',
  slip_fall: 'Slip / Fall',
  handling_materials: 'Handling Materials',
  electrical: 'Electrical',
  explosion_gas_fire: 'Gas / Fire / Explosion',
  handtools: 'Hand Tools',
  water_flooding: 'Water / Flooding',
  other: 'Other',
};

export default function HazardAnalysis({ selectedMineId }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [viewMode, setViewMode] = useState(selectedMineId ? 'mine' : 'global');

  const loadData = (mineId) => {
    setLoading(true);
    const url = mineId ? `/hazards?mine_id=${mineId}` : '/hazards';
    fetchAPI(url).then(setData).catch(console.error).finally(() => setLoading(false));
  };

  useEffect(() => {
    // Load global first
    loadData(null);
  }, []);

  useEffect(() => {
    if (selectedMineId) {
      setViewMode('mine');
      loadData(selectedMineId);
    }
  }, [selectedMineId]);

  const handleToggle = (mode) => {
    setViewMode(mode);
    loadData(mode === 'mine' ? selectedMineId : null);
  };

  if (loading) return <div className="loading"><div className="loading-spinner"></div>Loading hazard data...</div>;
  if (!data) return <div className="loading">Failed to load hazard data</div>;

  const hazards = data.hazards || {};
  const totalAccidents = data.total || 0;

  const barData = Object.entries(hazards)
    .map(([key, value]) => ({ name: HAZARD_LABELS[key] || key, count: value || 0 }))
    .sort((a, b) => b.count - a.count);

  const pieData = barData.map(d => ({
    ...d,
    percent: totalAccidents > 0 ? ((d.count / totalAccidents) * 100).toFixed(1) : '0.0'
  }));

  // Only non-zero slices in the pie (zero slices stack their labels on top of each other)
  const pieChartData = pieData.filter(d => d.count > 0);

  const isMineView = viewMode === 'mine' && selectedMineId;

  return (
    <div>
      <div className="page-header">
        <h2>{isMineView ? `Mine ${selectedMineId} — Hazard Analysis` : 'Hazard Analysis'}</h2>
        <p>{isMineView
          ? `Hazard breakdown for Mine ${selectedMineId} (${totalAccidents.toLocaleString()} recorded accidents)`
          : `Distribution of accident causes across ${totalAccidents.toLocaleString()} recorded coal mine accidents`}
        </p>
      </div>

      {/* View toggle */}
      {selectedMineId && (
        <div style={{ display: 'flex', gap: 8, marginBottom: 20 }}>
          <button className={`btn ${viewMode === 'mine' ? 'btn-primary' : 'btn-outline'}`}
            onClick={() => handleToggle('mine')} style={{ fontSize: 12, padding: '6px 16px' }}>
            Mine {selectedMineId}
          </button>
          <button className={`btn ${viewMode === 'global' ? 'btn-primary' : 'btn-outline'}`}
            onClick={() => handleToggle('global')} style={{ fontSize: 12, padding: '6px 16px' }}>
            All Mines (National)
          </button>
        </div>
      )}

      {!selectedMineId && (
        <div style={{ marginBottom: 20, padding: '10px 16px', background: 'rgba(37,99,235,0.06)',
          borderRadius: 8, fontSize: 13, color: 'var(--text-secondary)', border: '1px solid rgba(37,99,235,0.15)' }}>
          💡 Select a mine on the <strong>Risk Forecast</strong> page to see mine-specific hazards here.
        </div>
      )}

      <div className="charts-grid">
        <div className="chart-card">
          <div className="card-header"><div className="card-title">Accidents by Hazard Type</div></div>
          <ResponsiveContainer width="100%" height={320}>
            <BarChart data={barData} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis type="number" stroke="#94a3b8" fontSize={11} />
              <YAxis type="category" dataKey="name" stroke="#94a3b8" fontSize={11} width={140} />
              <Tooltip contentStyle={TT} />
              <Bar dataKey="count" fill="#2563eb" radius={[0, 3, 3, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <div className="card-header"><div className="card-title">Hazard Distribution</div></div>
          <ResponsiveContainer width="100%" height={320}>
            <PieChart>
              <Pie data={pieChartData} cx="50%" cy="50%" outerRadius={100} dataKey="count"
                label={({ name, percent }) => `${name} (${percent}%)`} labelLine={false}
                style={{ fontSize: 10 }}>
                {pieChartData.map((_, i) => <Cell key={i} fill={COLORS[i % COLORS.length]} />)}
              </Pie>
              <Tooltip contentStyle={TT} />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="card">
        <div className="card-header"><div className="card-title">Hazard Summary</div></div>
        <table className="data-table">
          <thead>
            <tr><th>Hazard Type</th><th>Accident Count</th><th>Percentage</th></tr>
          </thead>
          <tbody>
            {pieData.map((d, i) => (
              <tr key={d.name}>
                <td>
                  <span style={{ display: 'inline-block', width: 10, height: 10, borderRadius: 2, background: COLORS[i % COLORS.length], marginRight: 8, verticalAlign: 'middle' }}></span>
                  {d.name}
                </td>
                <td style={{ fontWeight: 600 }}>{d.count.toLocaleString()}</td>
                <td>{d.percent}%</td>
              </tr>
            ))}
            <tr style={{ fontWeight: 700, borderTop: '2px solid #e2e8f0' }}>
              <td>Total</td>
              <td>{totalAccidents.toLocaleString()}</td>
              <td>100%</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  );
}
