import { useState, useEffect } from 'react';
import { fetchAPI } from '../api';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';

const TOOLTIP_STYLE = { background: '#fff', border: '1px solid #e2e8f0', borderRadius: 6, fontSize: 12 };

export default function Dashboard() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAPI('/dashboard/summary').then(setData).catch(console.error).finally(() => setLoading(false));
  }, []);

  if (loading) return <div className="loading"><div className="loading-spinner"></div>Loading dashboard...</div>;
  if (!data) return <div className="loading">Failed to load dashboard data</div>;

  const { summary, yearly_trends } = data;

  return (
    <div>
      <div className="page-header">
        <h2>Dashboard</h2>
        <p>Historical safety overview of {summary.total_mines?.toLocaleString()} coal mines — Dataset coverage: {summary.min_year}–{summary.max_year}</p>
      </div>

      <div className="stats-grid">
        <div className="stat-card blue">
          <div className="stat-label">Total Mines</div>
          <div className="stat-value">{summary.total_mines?.toLocaleString()}</div>
          <div className="stat-sub">Coal mines in dataset</div>
        </div>
        <div className="stat-card amber">
          <div className="stat-label">Total Accidents</div>
          <div className="stat-value">{summary.total_accidents?.toLocaleString()}</div>
          <div className="stat-sub">Avg rate: {summary.avg_accident_rate?.toFixed(1)} per 200K hrs</div>
        </div>
        <div className="stat-card red">
          <div className="stat-label">Total Fatalities</div>
          <div className="stat-value">{summary.total_fatalities?.toLocaleString()}</div>
          <div className="stat-sub">Recorded {summary.min_year}–{summary.max_year}</div>
        </div>
      </div>

      <div className="charts-grid">
        <div className="chart-card">
          <div className="card-header"><div className="card-title">Accidents by Year</div></div>
          <ResponsiveContainer width="100%" height={260}>
            <BarChart data={yearly_trends}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="cal_yr" stroke="#94a3b8" fontSize={11} />
              <YAxis stroke="#94a3b8" fontSize={11} />
              <Tooltip contentStyle={TOOLTIP_STYLE} />
              <Bar dataKey="accidents" fill="#2563eb" radius={[2, 2, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <div className="card-header"><div className="card-title">Fatalities by Year</div></div>
          <ResponsiveContainer width="100%" height={260}>
            <BarChart data={yearly_trends}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="cal_yr" stroke="#94a3b8" fontSize={11} />
              <YAxis stroke="#94a3b8" fontSize={11} />
              <Tooltip contentStyle={TOOLTIP_STYLE} />
              <Bar dataKey="fatalities" fill="#dc2626" radius={[2, 2, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div style={{ marginTop: 16, padding: '12px 16px', background: 'rgba(59,130,246,0.06)', borderRadius: 8, fontSize: 13, color: 'var(--text-secondary)', border: '1px solid rgba(59,130,246,0.15)' }}>
        ℹ️ This dashboard shows historical accident records from the MSHA dataset.
        To generate a risk prediction for a specific mine, use the <strong>Risk Forecast</strong> page.
      </div>
    </div>
  );
}
