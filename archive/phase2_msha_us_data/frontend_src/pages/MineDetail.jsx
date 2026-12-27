import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { fetchAPI } from '../api';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';

const TT = { background: '#fff', border: '1px solid #e2e8f0', borderRadius: 6, fontSize: 12 };

export default function MineDetail() {
  const { mineId } = useParams();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAPI(`/mines/${mineId}`).then(setData).catch(console.error).finally(() => setLoading(false));
  }, [mineId]);

  if (loading) return <div className="loading"><div className="loading-spinner"></div>Loading mine details...</div>;
  if (!data) return <div className="loading">Mine not found</div>;

  const { mine, history } = data;
  const latest = history[history.length - 1] || {};

  return (
    <div>
      <div className="page-header">
        <Link to="/mines" style={{ color: '#2563eb', fontSize: 12, textDecoration: 'none', marginBottom: 6, display: 'inline-block' }}>
          ← Back to Mine Data
        </Link>
        <h2>{mine.mine_name || `Mine #${mineId}`}</h2>
        <p>{mine.state} · {mine.county || ''} · {mine.mine_type || 'Unknown Type'} · {mine.mine_status || ''}</p>
      </div>

      <div className="stats-grid">
        <div className="stat-card blue">
          <div className="stat-label">Years Active</div>
          <div className="stat-value">{history.length}</div>
          <div className="stat-sub">{history[0]?.cal_yr}–{latest.cal_yr}</div>
        </div>
        <div className="stat-card amber">
          <div className="stat-label">Total Accidents</div>
          <div className="stat-value">{history.reduce((s, h) => s + (h.total_accidents || 0), 0).toLocaleString()}</div>
        </div>
        <div className="stat-card red">
          <div className="stat-label">Total Fatalities</div>
          <div className="stat-value">{history.reduce((s, h) => s + (h.fatalities || 0), 0)}</div>
        </div>

      </div>

      <div className="charts-grid">
        <div className="chart-card">
          <div className="card-header"><div className="card-title">Accident Rate History</div></div>
          <ResponsiveContainer width="100%" height={250}>
            <LineChart data={history}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="cal_yr" stroke="#94a3b8" fontSize={11} />
              <YAxis stroke="#94a3b8" fontSize={11} />
              <Tooltip contentStyle={TT} />
              <Line type="monotone" dataKey="accident_rate" stroke="#d97706" strokeWidth={2} dot={{ r: 2 }} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <div className="card-header"><div className="card-title">Employees and Violations</div></div>
          <ResponsiveContainer width="100%" height={250}>
            <LineChart data={history}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="cal_yr" stroke="#94a3b8" fontSize={11} />
              <YAxis stroke="#94a3b8" fontSize={11} />
              <Tooltip contentStyle={TT} />
              <Line type="monotone" dataKey="total_employees" name="Employees" stroke="#2563eb" strokeWidth={2} dot={false} />
              <Line type="monotone" dataKey="total_violations" name="Violations" stroke="#dc2626" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="card" style={{ padding: 0, overflow: 'auto' }}>
        <div className="card-header" style={{ padding: '14px 16px' }}>
          <div className="card-title">Year-by-Year History</div>
        </div>
        <table className="data-table">
          <thead>
            <tr>
              <th>Year</th>
              <th>Employees</th>
              <th>Hours</th>
              <th>Accidents</th>
              <th>Fatalities</th>
              <th>Days Lost</th>
              <th>Violations</th>
              <th>S&S</th>
              <th>Rate</th>
            </tr>
          </thead>
          <tbody>
            {history.map(h => (
              <tr key={h.cal_yr}>
                <td style={{ fontWeight: 600 }}>{h.cal_yr}</td>
                <td>{h.total_employees}</td>
                <td>{h.total_employee_hours?.toLocaleString()}</td>
                <td style={{ color: h.total_accidents > 0 ? '#d97706' : '#94a3b8' }}>{h.total_accidents}</td>
                <td style={{ color: h.fatalities > 0 ? '#dc2626' : '#94a3b8', fontWeight: h.fatalities > 0 ? 700 : 400 }}>{h.fatalities}</td>
                <td>{h.days_lost}</td>
                <td>{h.total_violations || 0}</td>
                <td>{h.ss_violations || 0}</td>
                <td>{h.accident_rate?.toFixed(1)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
