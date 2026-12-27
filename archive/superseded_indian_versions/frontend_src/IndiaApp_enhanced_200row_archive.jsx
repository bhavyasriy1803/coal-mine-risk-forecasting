// ARCHIVED 2026-10-28 — superseded UI for the 200-row enhanced panel; not imported.
// Active UI: IndiaApp.jsx. See indian_coal_safety_data/evaluation_audit_20261028/AUDIT_REPORT_20261028.md
import { useEffect, useMemo, useState } from 'react';
import { Activity, BarChart3, Database, FileCheck2, Search, ShieldCheck, TrendingUp, AlertTriangle, Zap } from 'lucide-react';
import { Bar, BarChart, CartesianGrid, Cell, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis, RadarChart, PolarGrid, PolarAngleAxis, Radar } from 'recharts';
import './IndiaApp.css';

const API = '/api/india';
const SUBS = ['BCCL','CCL','ECL','MCL','NCL','NEC','SECL','WCL'];
const TABS = [
  ['overview','Overview',BarChart3],
  ['predict','Risk Prediction',ShieldCheck],
  ['whatif','What-If Analysis',Zap],
  ['company','Subsidiary Data',Database],
  ['mines','Mine Records',Activity],
  ['methods','Methods & Sources',FileCheck2],
];
const RISK_COLORS = { HIGH:'#ff4d6a', MEDIUM:'#ffb347', LOW:'#60d6b0' };

async function get(path) {
  const r = await fetch(`${API}${path}`);
  if (!r.ok) throw new Error((await r.json()).detail || `Request failed (${r.status})`);
  return r.json();
}
async function post(path, body) {
  const r = await fetch(`${API}${path}`, { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body) });
  const d = await r.json();
  if (!r.ok) throw new Error(d.detail || 'Request failed');
  return d;
}

function MetricCard({ label, value, note, color }) {
  return <article className="india-card metric-card"><span>{label}</span><strong style={color?{color}:{}}>{value}</strong>{note && <small>{note}</small>}</article>;
}

function RiskBadge({ level }) {
  return <span className="risk-badge" style={{ background: RISK_COLORS[level] || '#666' }}>{level} RISK</span>;
}

function App() {
  const [tab, setTab] = useState('overview');
  const [overview, setOverview] = useState(null);
  const [modelInfo, setModelInfo] = useState(null);
  const [company, setCompany] = useState('BCCL');
  const [series, setSeries] = useState(null);
  const [prediction, setPrediction] = useState(null);
  const [predSub, setPredSub] = useState('SECL');
  const [whatifResult, setWhatifResult] = useState(null);
  const [wfSub, setWfSub] = useState('ECL');
  const [wfFA, setWfFA] = useState(5);
  const [wfSA, setWfSA] = useState(15);
  const [wfSI, setWfSI] = useState(20);
  const [mineRows, setMineRows] = useState([]);
  const [mineCount, setMineCount] = useState(0);
  const [mineYear, setMineYear] = useState('');
  const [mineQuery, setMineQuery] = useState('');
  const [mineSearch, setMineSearch] = useState('');
  const [status, setStatus] = useState('Loading…');
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([get('/overview'), get('/model-info')]).then(([o, m]) => {
      setOverview(o); setModelInfo(m); setStatus('Indian data loaded');
    }).catch(e => { setError(e.message); setStatus('Backend unavailable'); });
  }, []);

  useEffect(() => {
    if (tab !== 'company' && tab !== 'overview') return;
    get(`/company-series?subsidiary=${company}`).then(setSeries).catch(e => setError(e.message));
  }, [tab, company]);

  useEffect(() => {
    if (tab !== 'mines') return;
    const params = new URLSearchParams({ limit: '100' });
    if (mineYear) params.set('year', mineYear);
    if (mineSearch.trim()) params.set('search', mineSearch.trim());
    get(`/mine-records?${params}`).then(d => { setMineRows(d.records); setMineCount(d.total); }).catch(e => setError(e.message));
  }, [tab, mineYear, mineSearch]);

  async function runPredict() {
    setError(''); setPrediction(null);
    try { setPrediction(await post('/predict', { subsidiary: predSub })); } catch (e) { setError(e.message); }
  }

  async function runWhatIf() {
    setError(''); setWhatifResult(null);
    try { setWhatifResult(await post('/what-if', { subsidiary:wfSub, lag1_fatal_accidents:wfFA, lag1_serious_accidents:wfSA, lag1_serious_injuries:wfSI })); } catch (e) { setError(e.message); }
  }

  const chartData = useMemo(() => {
    if (!series?.records) return [];
    return series.records.map(r => ({ year: r.year, fatal_accidents: r.fatal_accidents, serious_accidents: r.serious_accidents, fatalities: r.fatalities }));
  }, [series]);

  const trendData = useMemo(() => overview?.yearly_trends || [], [overview]);

  const subBarData = useMemo(() => {
    if (!overview?.subsidiary_summary) return [];
    return overview.subsidiary_summary.map(s => ({
      name: s.subsidiary, total: s.total_fatal_accidents, avg: Math.round(s.avg_fatal_accidents * 10) / 10,
    }));
  }, [overview]);

  return <div className="india-shell">
    <aside className="india-sidebar">
      <div className="brand-lockup"><div className="brand-mark">M</div><div><b>MineSight</b><small>INDIA · SAFETY INTELLIGENCE</small></div></div>
      <nav>{TABS.map(([key, label, Icon]) => <button key={key} className={tab===key?'active':''} onClick={()=>setTab(key)}><Icon size={18}/>{label}</button>)}</nav>
      <div className="sidebar-status"><div className={`status-dot ${overview ? 'ok' : ''}`}/>{status}</div>
    </aside>
    <main className="india-main">
      <header className="page-header"><h1>{TABS.find(([k])=>k===tab)?.[1]}</h1>{error && <div className="error-bar" onClick={()=>setError('')}><AlertTriangle size={14}/>{error}</div>}</header>

      {/* ===== OVERVIEW ===== */}
      {tab === 'overview' && overview && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">INDIAN COAL MINE SAFETY</span><h2>25-Year Safety Intelligence Dashboard</h2><p>Data from DGMS and Ministry of Coal official reports (1999–2023). No MSHA/foreign data.</p></div>
        <div className="metric-grid">
          <MetricCard label="Total Observations" value={overview.total_observations} note="8 subsidiaries × 25 years"/>
          <MetricCard label="Total Fatal Accidents" value={overview.total_fatal_accidents} note={overview.year_range} color="#ff4d6a"/>
          <MetricCard label="Total Fatalities" value={overview.total_fatalities} note="All CIL subsidiaries"/>
          <MetricCard label="Total Serious Accidents" value={overview.total_serious_accidents} note="Leading safety indicator"/>
        </div>
        <div className="chart-grid">
          <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">TREND</span><h3>Annual Fatal Accidents (All Subsidiaries)</h3></div></div>
            <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><LineChart data={trendData} margin={{top:10,right:14,left:0,bottom:0}}><CartesianGrid strokeDasharray="3 4" stroke="#243341"/><XAxis dataKey="year" tick={{fill:'#8fa4b5',fontSize:11}} tickLine={false}/><YAxis allowDecimals={false} tick={{fill:'#8fa4b5',fontSize:11}} tickLine={false} axisLine={false}/><Tooltip contentStyle={{background:'#101a24',border:'1px solid #2a3c4b',borderRadius:10}}/><Line type="monotone" dataKey="fatal_accidents" name="Fatal Accidents" stroke="#ff4d6a" strokeWidth={2.5} dot={{r:2}}/><Line type="monotone" dataKey="fatalities" name="Fatalities" stroke="#ffb347" strokeWidth={2} dot={false} strokeDasharray="5 3"/></LineChart></ResponsiveContainer></div>
          </article>
          <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">COMPARISON</span><h3>Fatal Accidents by Subsidiary (Total)</h3></div></div>
            <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><BarChart data={subBarData} margin={{top:10,right:14,left:0,bottom:0}}><CartesianGrid strokeDasharray="3 4" stroke="#243341"/><XAxis dataKey="name" tick={{fill:'#8fa4b5',fontSize:11}}/><YAxis tick={{fill:'#8fa4b5',fontSize:11}} tickLine={false} axisLine={false}/><Tooltip contentStyle={{background:'#101a24',border:'1px solid #2a3c4b',borderRadius:10}}/><Bar dataKey="total" name="Total Fatal Accidents" radius={[4,4,0,0]}>{subBarData.map((e,i) => <Cell key={i} fill={['#60d6b0','#4fc3f7','#ff4d6a','#ffb347','#b39ddb','#81c784','#e57373','#aed581'][i]}/>)}</Bar></BarChart></ResponsiveContainer></div>
          </article>
        </div>
      </section>}

      {/* ===== RISK PREDICTION ===== */}
      {tab === 'predict' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">EXPLAINABLE AI</span><h2>Risk Prediction & Explanation</h2><p>Predict next-year fatal accidents using enhanced Poisson model with 5 features.</p></div>
        <div className="predict-controls">
          <label>Select Subsidiary:
            <select value={predSub} onChange={e=>setPredSub(e.target.value)}>{SUBS.map(s=><option key={s}>{s}</option>)}</select>
          </label>
          <button className="btn-predict" onClick={runPredict}><ShieldCheck size={18}/>Predict Risk</button>
        </div>
        {prediction && <div className="prediction-results">
          <div className="pred-header">
            <div><h3>{prediction.subsidiary}</h3><p>Forecast Year: {prediction.forecast_year}</p></div>
            <RiskBadge level={prediction.risk_level}/>
          </div>
          <div className="metric-grid">
            <MetricCard label="Predicted Fatal Accidents" value={prediction.predicted_fatal_accidents} color={RISK_COLORS[prediction.risk_level]}/>
            <MetricCard label="Rounded Prediction" value={prediction.predicted_rounded}/>
            <MetricCard label="Baseline (Last Year)" value={prediction.persistence_baseline} note="Persistence"/>
          </div>
          <article className="india-card"><span className="eyebrow">FEATURE CONTRIBUTIONS</span><h3>Why this prediction? (Explainable AI)</h3>
            <div className="explanation-grid">{prediction.explanation?.feature_effects?.map((e,i) =>
              <div key={i} className="effect-row"><span className="effect-name">{e.feature}</span><div className="effect-bar-wrap"><div className="effect-bar" style={{width:`${Math.min(Math.abs(e.contribution)*300,100)}%`, background:e.contribution>0?'#ff4d6a':'#60d6b0'}}/></div><span className="effect-val">{e.contribution>0?'+':''}{e.contribution.toFixed(4)}</span></div>
            )}</div>
            <p className="small-note">Positive = increases risk. Negative = decreases risk. Scale: log expected count.</p>
            <div className="input-summary"><b>Input features:</b> Fatal accidents (prev year): {prediction.input_features.lag1_fatal_accidents} · Serious accidents: {prediction.input_features.lag1_serious_accidents} · Serious injuries: {prediction.input_features.lag1_serious_injuries}</div>
          </article>
        </div>}
      </section>}

      {/* ===== WHAT-IF ===== */}
      {tab === 'whatif' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">SCENARIO ANALYSIS</span><h2>What-If Risk Simulator</h2><p>Explore how changes in safety indicators affect predicted risk.</p></div>
        <div className="whatif-controls">
          <label>Subsidiary: <select value={wfSub} onChange={e=>setWfSub(e.target.value)}>{SUBS.map(s=><option key={s}>{s}</option>)}</select></label>
          <label>Fatal Accidents (prev year): <input type="number" value={wfFA} onChange={e=>setWfFA(+e.target.value)} min={0} max={50}/></label>
          <label>Serious Accidents (prev year): <input type="number" value={wfSA} onChange={e=>setWfSA(+e.target.value)} min={0} max={300}/></label>
          <label>Serious Injuries (prev year): <input type="number" value={wfSI} onChange={e=>setWfSI(+e.target.value)} min={0} max={300}/></label>
          <button className="btn-predict" onClick={runWhatIf}><Zap size={18}/>Run Scenarios</button>
        </div>
        {whatifResult && <div className="whatif-results">
          <div className="pred-header"><div><h3>{whatifResult.subsidiary}</h3><p>Base prediction: <b>{whatifResult.base_prediction}</b> fatal accidents</p></div><RiskBadge level={whatifResult.risk_level}/></div>
          <article className="india-card"><span className="eyebrow">SCENARIO COMPARISON</span><h3>Impact of changing serious accidents</h3>
            <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><BarChart data={whatifResult.scenarios} margin={{top:10,right:14,left:0,bottom:0}}><CartesianGrid strokeDasharray="3 4" stroke="#243341"/><XAxis dataKey="scenario" tick={{fill:'#8fa4b5',fontSize:10}}/><YAxis tick={{fill:'#8fa4b5',fontSize:11}} tickLine={false} axisLine={false}/><Tooltip contentStyle={{background:'#101a24',border:'1px solid #2a3c4b',borderRadius:10}}/><Bar dataKey="predicted_fatal_accidents" name="Predicted Fatal Accidents" radius={[4,4,0,0]}>{whatifResult.scenarios.map((s,i) => <Cell key={i} fill={s.predicted_fatal_accidents > whatifResult.base_prediction ? '#ff4d6a' : '#60d6b0'}/>)}</Bar></BarChart></ResponsiveContainer></div>
            <p className="small-note">{whatifResult.interpretation}</p>
          </article>
        </div>}
      </section>}

      {/* ===== SUBSIDIARY DATA ===== */}
      {tab === 'company' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">HISTORICAL DATA</span><h2>Subsidiary Safety Records</h2><p>25 years of safety data for each CIL subsidiary.</p></div>
        <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">TREND</span><h3>{company} · Fatal Accidents & Serious Accidents</h3></div>
          <select value={company} onChange={e=>setCompany(e.target.value)}>{SUBS.map(x=><option key={x}>{x}</option>)}</select></div>
          <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><LineChart data={chartData} margin={{top:10,right:14,left:0,bottom:0}}><CartesianGrid strokeDasharray="3 4" stroke="#243341"/><XAxis dataKey="year" tick={{fill:'#8fa4b5',fontSize:11}} tickLine={false}/><YAxis allowDecimals={false} tick={{fill:'#8fa4b5',fontSize:11}} tickLine={false} axisLine={false}/><Tooltip contentStyle={{background:'#101a24',border:'1px solid #2a3c4b',borderRadius:10}}/><Line type="monotone" dataKey="fatal_accidents" name="Fatal Accidents" stroke="#ff4d6a" strokeWidth={2.5} dot={{r:2}}/><Line type="monotone" dataKey="serious_accidents" name="Serious Accidents" stroke="#4fc3f7" strokeWidth={2} dot={false}/></LineChart></ResponsiveContainer></div>
        </article>
        <article className="india-card table-card"><h3>Data Records</h3><div className="table-scroll"><table><thead><tr><th>Year</th><th>Fatal Acc.</th><th>Fatalities</th><th>Serious Acc.</th><th>Serious Inj.</th><th>Production (MT)</th></tr></thead><tbody>{series?.records?.map(r => <tr key={r.year}><td>{r.year}</td><td><b>{r.fatal_accidents}</b></td><td>{r.fatalities}</td><td>{r.serious_accidents}</td><td>{r.serious_injuries}</td><td>{r.coal_production_mt || '—'}</td></tr>)}</tbody></table></div></article>
      </section>}

      {/* ===== MINE RECORDS ===== */}
      {tab === 'mines' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">LOK SABHA QUESTION 181</span><h2>Mine-wise accident records</h2><p>Individual mine accident data (2020–2024). Separate descriptive dataset.</p></div>
        <div className="filter-row">
          <select value={mineYear} onChange={e=>setMineYear(e.target.value)}><option value="">All years</option>{[2020,2021,2022,2023,2024].map(y=><option key={y}>{y}</option>)}</select>
          <div className="search-control"><Search size={16}/><input value={mineQuery} onChange={e=>setMineQuery(e.target.value)} onKeyDown={e=>e.key==='Enter'&&setMineSearch(mineQuery)} placeholder="Search mine name…"/><button onClick={()=>setMineSearch(mineQuery)}>Search</button></div>
          <span>{mineCount} records</span>
        </div>
        <article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Year</th><th>State</th><th>Mine</th><th>Fatal Acc.</th><th>Fatalities</th><th>Serious Acc.</th></tr></thead><tbody>{mineRows.map((r,i) => <tr key={i}><td>{r.year || r.Year}</td><td>{r.state || r.State}</td><td>{r.mine_name || r.Mine}</td><td>{r.fatal_accidents}</td><td>{r.fatalities}</td><td>{r.serious_accidents}</td></tr>)}</tbody></table></div></article>
      </section>}

      {/* ===== METHODS ===== */}
      {tab === 'methods' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">METHODOLOGY</span><h2>Methods & Sources</h2><p>All data is from Indian government sources. No MSHA or foreign data used.</p></div>
        <div className="content-grid method-grid">
          <article className="india-card"><span className="eyebrow">ENHANCED MODEL</span><h3>Multi-feature Poisson Regression</h3><dl>
            <dt>Target</dt><dd>Next-year fatal accident count per CIL subsidiary</dd>
            <dt>Features (5)</dt><dd>Subsidiary identity · Lag-1 fatal accidents · Lag-1 serious accidents · Lag-1 serious injuries · Year trend</dd>
            <dt>Data</dt><dd>200 panel rows (8 subs × 25 years, 1999–2023)</dd>
            <dt>Train / Test</dt><dd>136 train (2000–2016) / 56 test (2017–2023)</dd>
            <dt>Models compared</dt><dd>Persistence baseline · Basic Poisson · Enhanced Poisson · Gradient Boosting</dd>
          </dl></article>
          <article className="india-card"><span className="eyebrow">EVALUATION</span><h3>Model Comparison</h3>
            {modelInfo?.metrics?.map(m => <div className="metric-row" key={m.model}><b>{m.model}</b><span>MAE {m.mae?.toFixed?.(2) ?? m.mae} · RMSE {m.rmse?.toFixed?.(2) ?? m.rmse}</span></div>)}
          </article>
          <article className="india-card"><span className="eyebrow">FEATURE IMPORTANCE</span><h3>What drives predictions?</h3>
            {modelInfo?.feature_importance?.slice(0,8).map((f,i) => <div className="metric-row" key={i}><b>{f.feature?.replace('sub__subsidiary_','').replace('num__','')}</b><span>Coef: {(f.coefficient ?? 0).toFixed(4)}</span></div>)}
          </article>
        </div>
        <article className="india-card sources-card"><span className="eyebrow">DATA SOURCES</span><h3>Indian Source Register</h3><ul>
          <li><b>DGMS Annual Reports</b> — Fatal & serious accident counts (1999–2023)</li>
          <li><b>Ministry of Coal Ch8</b> — Safety statistics by subsidiary</li>
          <li><b>Ministry of Coal Ch9</b> — Coal production by subsidiary (2018–2025)</li>
          <li><b>DGMS SANKET 2024</b> — Accident cause categories</li>
          <li><b>Lok Sabha Q.181</b> — Mine-level accident records (2020–2024)</li>
          <li><b>Coal Mine Star Rating Portal</b> — Mine safety ratings</li>
        </ul></article>
      </section>}

      <footer className="india-footer">MineSight · Indian-only coal mine safety intelligence · Data: DGMS + Ministry of Coal · Capstone Project</footer>
    </main>
  </div>;
}

export default App;
