import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { fetchAPI } from '../api';

export default function MineExplorer() {
  const [mines, setMines] = useState([]);
  const [total, setTotal] = useState(0);
  const [search, setSearch] = useState('');
  const [state, setState] = useState('');
  const [page, setPage] = useState(1);
  const [states, setStates] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAPI('/filters').then(d => setStates(d.states || [])).catch(console.error);
  }, []);

  useEffect(() => {
    setLoading(true);
    const params = new URLSearchParams({ page, limit: 50 });
    if (search) params.set('search', search);
    if (state) params.set('state', state);
    fetchAPI(`/mines?${params}`).then(d => {
      setMines(d.mines || []);
      setTotal(d.total || 0);
    }).catch(console.error).finally(() => setLoading(false));
  }, [page, search, state]);

  return (
    <div>
      <div className="page-header">
        <h2>Mine Data</h2>
        <p>Browse and search {total.toLocaleString()} coal mines — historical records from the MSHA dataset (2000–2025)</p>
      </div>

      <div className="card" style={{ marginBottom: 16 }}>
        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
          <input className="search-input" style={{ flex: 1, minWidth: 200, paddingLeft: 12 }}
            placeholder="Search by mine name or ID..."
            value={search}
            onChange={e => { setSearch(e.target.value); setPage(1); }} />
          <select value={state} onChange={e => { setState(e.target.value); setPage(1); }}>
            <option value="">All States</option>
            {states.map(s => <option key={s} value={s}>{s}</option>)}
          </select>
        </div>
      </div>

      <div className="card" style={{ padding: 0, overflow: 'auto' }}>
        {loading ? (
          <div className="loading"><div className="loading-spinner"></div>Loading mines...</div>
        ) : (
          <table className="data-table">
            <thead>
              <tr>
                <th>Mine ID</th>
                <th>Mine Name</th>
                <th>State</th>
                <th>Type</th>
                <th>Employees</th>
                <th>Latest Year</th>
                <th>Accidents</th>
              </tr>
            </thead>
            <tbody>
              {mines.map(m => (
                <tr key={m.mine_id}>
                  <td><Link to={`/mines/${m.mine_id}`}>{m.mine_id}</Link></td>
                  <td style={{ fontWeight: 500 }}>{m.mine_name}</td>
                  <td>{m.state}</td>
                  <td>{m.mine_type || '—'}</td>
                  <td>{m.latest_employees || '—'}</td>
                  <td>{m.latest_year}</td>
                  <td>{m.latest_accidents ?? '—'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>

      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 12 }}>
        <span style={{ fontSize: 12, color: '#94a3b8' }}>
          Showing {(page-1)*50 + 1}–{Math.min(page*50, total)} of {total.toLocaleString()} mines
        </span>
        <div style={{ display: 'flex', gap: 6 }}>
          <button className="btn btn-outline" disabled={page <= 1} onClick={() => setPage(p => p - 1)}>Previous</button>
          <button className="btn btn-outline" disabled={page * 50 >= total} onClick={() => setPage(p => p + 1)}>Next</button>
        </div>
      </div>
    </div>
  );
}
