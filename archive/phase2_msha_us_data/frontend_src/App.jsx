import { useState, useEffect } from 'react';
import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom';
import { BarChart3, Database, Shield, TrendingUp, AlertTriangle, FlaskConical, LogOut } from 'lucide-react';
import Dashboard from './pages/Dashboard';
import MineExplorer from './pages/MineExplorer';
import MineDetail from './pages/MineDetail';
import RiskPrediction from './pages/RiskPrediction';
import Trends from './pages/Trends';
import HazardAnalysis from './pages/HazardAnalysis';
import WhatIf from './pages/WhatIf';
// Model Performance page (pages/ModelPerformance.jsx) is intentionally not linked in the UI;
// evaluation results remain in models/evaluation and notebooks/Model_Evaluation.ipynb.
import Login from './pages/Login';
import './index.css';

function App() {
  const [token, setToken] = useState(() => localStorage.getItem('auth_token') || '');
  const [username, setUsername] = useState(() => localStorage.getItem('auth_user') || '');
  const [selectedMineId, setSelectedMineId] = useState(() => {
    try { return localStorage.getItem('coal_mine_selected_id') || ''; } catch { return ''; }
  });
  const [selectedYear, setSelectedYear] = useState(() => {
    try { return localStorage.getItem('coal_mine_selected_year') || ''; } catch { return ''; }
  });

  const handleLogin = (newToken, user) => {
    setToken(newToken);
    setUsername(user);
    localStorage.setItem('auth_token', newToken);
    localStorage.setItem('auth_user', user);
  };

  const handleLogout = () => {
    setToken('');
    setUsername('');
    localStorage.removeItem('auth_token');
    localStorage.removeItem('auth_user');
  };

  // Verify token on load
  useEffect(() => {
    if (!token) return;
    fetch('http://localhost:8000/api/auth/verify', {
      headers: { 'Authorization': `Bearer ${token}` },
    }).then(res => {
      if (!res.ok) handleLogout();
    }).catch(() => {});
  }, []);

  const handleMineSelected = (mineId, year = '') => {
    const idStr = mineId ? String(mineId).trim() : '';
    const yrStr = year ? String(year).trim() : '';
    setSelectedMineId(idStr);
    setSelectedYear(yrStr);
    try {
      if (idStr) localStorage.setItem('coal_mine_selected_id', idStr);
      else localStorage.removeItem('coal_mine_selected_id');
      if (yrStr) localStorage.setItem('coal_mine_selected_year', yrStr);
      else localStorage.removeItem('coal_mine_selected_year');
    } catch {}
  };

  if (!token) {
    return <Login onLogin={handleLogin} />;
  }

  return (
    <BrowserRouter>
      <div className="app-layout">
        <aside className="sidebar">
          <div className="sidebar-header">
            <div className="sidebar-logo">
              <h1>
                MineSight
                <span>Coal Mine Safety Risk Forecasting</span>
              </h1>
            </div>
          </div>
          <nav className="sidebar-nav">
            <div className="nav-section-title">Overview</div>
            <NavLink to="/" end className={({isActive}) => `nav-link ${isActive ? 'active' : ''}`}>
              <BarChart3 /> Dashboard
            </NavLink>
            <NavLink to="/mines" className={({isActive}) => `nav-link ${isActive ? 'active' : ''}`}>
              <Database /> Mine Data
            </NavLink>

            <div className="nav-section-title">Analysis</div>
            <NavLink to="/predict" className={({isActive}) => `nav-link ${isActive ? 'active' : ''}`}>
              <Shield /> Risk Forecast
            </NavLink>
            <NavLink to="/trends" className={({isActive}) => `nav-link ${isActive ? 'active' : ''}`}>
              <TrendingUp /> Risk Trends
            </NavLink>
            <NavLink to="/hazards" className={({isActive}) => `nav-link ${isActive ? 'active' : ''}`}>
              <AlertTriangle /> Hazard Analysis
            </NavLink>
            <NavLink to="/whatif" className={({isActive}) => `nav-link ${isActive ? 'active' : ''}`}>
              <FlaskConical /> What-If Analysis
            </NavLink>
          </nav>

          <div style={{ marginTop: 'auto' }}>
            {selectedMineId && (
              <div style={{ padding: '10px 20px', borderTop: '1px solid var(--border)',
                background: 'rgba(37,99,235,0.06)' }}>
                <div style={{ fontSize: 10, fontWeight: 600, textTransform: 'uppercase',
                  color: 'var(--text-muted)', letterSpacing: '0.05em', marginBottom: 4 }}>
                  Selected Mine
                </div>
                <div style={{ fontSize: 13, fontWeight: 600, color: 'var(--accent-blue)' }}>
                  Mine {selectedMineId}
                </div>
                <button onClick={() => handleMineSelected('', '')}
                  style={{ fontSize: 11, color: 'var(--text-muted)', background: 'none',
                    border: 'none', cursor: 'pointer', padding: 0, marginTop: 2,
                    textDecoration: 'underline' }}>
                  Clear selection
                </button>
              </div>
            )}
            <div style={{ padding: '16px 20px', borderTop: '1px solid var(--border)' }}>
            <div style={{ fontSize: 12, color: 'var(--text-muted)', marginBottom: 8 }}>
              Signed in as <strong style={{ color: 'var(--text-secondary)' }}>{username}</strong>
            </div>
            <button onClick={handleLogout} className="btn btn-outline" style={{
              width: '100%', fontSize: 12, padding: '6px 12px', display: 'flex',
              alignItems: 'center', gap: 6, justifyContent: 'center',
            }}>
              <LogOut size={14} /> Sign Out
            </button>
            </div>
          </div>
        </aside>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/mines" element={<MineExplorer />} />
            <Route path="/mines/:mineId" element={<MineDetail />} />
            <Route
              path="/predict"
              element={
                <RiskPrediction
                  selectedMineId={selectedMineId}
                  selectedYear={selectedYear}
                  onMineSelected={handleMineSelected}
                />
              }
            />
            <Route path="/trends" element={<Trends selectedMineId={selectedMineId} />} />
            <Route path="/hazards" element={<HazardAnalysis selectedMineId={selectedMineId} />} />
            <Route
              path="/whatif"
              element={
                <WhatIf
                  sharedMineId={selectedMineId}
                  sharedYear={selectedYear}
                  onMineChanged={handleMineSelected}
                />
              }
            />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

export default App;
