import { useEffect, useMemo, useState } from 'react';
import { Activity, BarChart3, Database, FileCheck2, Info, Search, ShieldCheck, TrendingUp } from 'lucide-react';
import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import './IndiaApp.css';

const API = '/api/india';
const TABS = [
  ['overview', 'Overview', BarChart3],
  ['forecast', 'Historical hindcast', TrendingUp],
  ['company', 'Subsidiary data', Database],
  ['mines', 'Mine records', Activity],
  ['methods', 'Methods & sources', FileCheck2],
];

async function get(path) {
  const r = await fetch(`${API}${path}`);
  if (!r.ok) throw new Error((await r.json()).detail || `Request failed (${r.status})`);
  return r.json();
}

function MetricCard({ label, value, note }) {
  return <article className="india-card metric-card"><span>{label}</span><strong>{value}</strong><small>{note}</small></article>;
}

function App() {
  const [tab, setTab] = useState('overview');
  const [overview, setOverview] = useState(null);
  const [modelInfo, setModelInfo] = useState(null);
  const [company, setCompany] = useState('BCCL');
  const [series, setSeries] = useState(null);
  const [forecast, setForecast] = useState(null);
  const [forecastYear, setForecastYear] = useState('2009');
  const [mineRows, setMineRows] = useState([]);
  const [mineCount, setMineCount] = useState(0);
  const [mineYear, setMineYear] = useState('');
  const [mineQuery, setMineQuery] = useState('');
  const [mineSearch, setMineSearch] = useState('');
  const [status, setStatus] = useState('Loading Indian project data…');
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([get('/overview'), get('/model-info')]).then(([o, m]) => {
      setOverview(o); setModelInfo(m); setStatus('Indian data and model artifacts loaded');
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
    get(`/mine-records?${params}`).then(data => { setMineRows(data.records); setMineCount(data.total); }).catch(e => setError(e.message));
  }, [tab, mineYear, mineSearch]);

  const chartData = useMemo(() => {
    if (!series?.records) return [];
    const byYear = new Map(series.records.map(r => [Number(r.reporting_year), r.fatal_accidents]));
    return Array.from({ length: 22 }, (_, i) => 1999 + i).map(year => ({ year, count: byYear.get(year) ?? null }));
  }, [series]);

  async function runForecast() {
    setError(''); setForecast(null);
    try {
      const r = await fetch(`${API}/hindcast`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ subsidiary: company, forecast_year: Number(forecastYear) }) });
      const data = await r.json();
      if (!r.ok) throw new Error(data.detail || 'Forecast request failed');
      setForecast(data);
    } catch (e) { setError(e.message); }
  }

  const activeTab = TABS.find(([key]) => key === tab)?.[1];

  return <div className="india-shell">
    <aside className="india-sidebar">
      <div className="brand-lockup"><div className="brand-mark">M</div><div><b>MineSight</b><small>INDIA · SAFETY INTELLIGENCE</small></div></div>
      <div className="scope-chip"><ShieldCheck size={15} /> Indian coal data only</div>
      <nav>{TABS.map(([key, label, Icon]) => <button key={key} className={tab === key ? 'active' : ''} onClick={() => { setTab(key); setError(''); }}><Icon size={17} />{label}</button>)}</nav>
      <div className="sidebar-foot"><span className="status-dot" />{status}<small>Source-vintage-aware demonstration</small></div>
    </aside>
    <main className="india-main">
      <header className="india-topbar"><div><div className="eyebrow">MINESIGHT / INDIAN COAL SAFETY</div><h1>{activeTab}</h1></div><div className="top-badge"><span>CAPSTONE DEMO</span><b>2026</b></div></header>
      {error && <div className="error-banner"><Info size={16} />{error}</div>}

      {tab === 'overview' && overview && <section className="page-content">
        <div className="hero-panel"><div><div className="eyebrow light">EXPLAINABLE SAFETY FORECASTING</div><h2>Indian coal safety,<br /><em>with source context.</em></h2><p>A source-policy-filtered one-year fatal-accident hindcast, paired with a separate mine-record explorer.</p><button className="primary-button" onClick={() => setTab('forecast')}>Open hindcast demo <TrendingUp size={16} /></button></div><div className="hero-orbit"><div className="orbit-ring"><div className="orbit-core"><Activity size={34} /><b>IN</b></div><span className="orbit-node node-a">DGMS</span><span className="orbit-node node-b">MoC</span><span className="orbit-node node-c">LOK SABHA</span></div></div></div>
        <div className="metric-grid">
          <MetricCard label="Eligible target rows" value={overview.panel.rows} note={`Policy-screened · ${overview.panel.first_year}–${overview.panel.last_year}`} />
          <MetricCard label="Mine accident records" value={overview.mine_level.rows} note="2020–2024 · incident-listed records" />
          <MetricCard label="Hindcast horizon" value="1 year" note="Historical next-calendar-year count" />
          <MetricCard label="Independent entities" value="8" note="CIL aggregate excluded from fitting" />
        </div>
        <div className="content-grid">
          <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">HISTORICAL SERIES</span><h3>Subsidiary fatal accidents</h3></div><select value={company} onChange={e => setCompany(e.target.value)}>{overview.panel.subsidiaries.map(x => <option key={x}>{x}</option>)}</select></div>
            <SeriesChart data={chartData} />
            <p className="small-note">Fatal accidents are event counts. They are distinct from fatalities and are not exposure-adjusted rates.</p>
          </article>
          <article className="india-card readiness-card"><span className="eyebrow">MODEL READINESS</span><h3>Exploratory historical hindcast</h3><div className="readiness-score"><span>CHRONOLOGICAL TEST</span><b>2007—2009</b></div><p>The active model uses the 110-row source-policy-eligible target and evaluates 23 exact-lag observations. No eligible recent target block supports a current-year forecast.</p><div className="readiness-divider" /><ul><li>Training targets: 2000–2006</li><li>Exact prior-year count + subsidiary identity</li><li>No CIL aggregates or mine rows in the model</li><li>Historical estimate, not a current or operational forecast</li></ul></article>
        </div>
        <div className="notice-strip"><Info size={17} /><div><b>Read the scope before interpreting a forecast.</b><span>The 502 mine-wise records are accident-listed only; no complete operating-mine roster or verified zero-event observations are available.</span></div><button onClick={() => setTab('methods')}>Data limitations →</button></div>
      </section>}

      {tab === 'forecast' && <section className="page-content"><div className="section-intro"><span className="eyebrow">HISTORICAL OUT-OF-TIME HINDCAST</span><h2>Inspect a one-year hindcast</h2><p>Compare the Poisson model's historical prediction with the observed fatal-accident count. This is not a forecast for the current year or a mine-specific risk score.</p></div>
        <div className="forecast-layout"><article className="india-card forecast-control"><label htmlFor="company-select">Subsidiary</label><select id="company-select" value={company} onChange={e => { setCompany(e.target.value); setForecast(null); }}>{(overview?.panel.subsidiaries || ['BCCL','CCL','ECL','MCL','NCL','NEC','SECL','WCL']).map(x => <option key={x}>{x}</option>)}</select><label htmlFor="hindcast-year">Historical target year</label><select id="hindcast-year" value={forecastYear} onChange={e => { setForecastYear(e.target.value); setForecast(null); }}>{[2007, 2008, 2009].map(y => <option key={y}>{y}</option>)}</select><p>Only eligible observations with an eligible observation in the immediately preceding calendar year can be scored.</p><button className="primary-button full" onClick={runForecast}>Run historical hindcast <TrendingUp size={16} /></button><div className="model-mini"><b>Model</b><span>Poisson regression · lag-1 + subsidiary</span></div></article>
          {forecast ? <article className="india-card forecast-result"><span className="eyebrow">HISTORICAL MODEL ESTIMATE · {forecast.forecast_year}</span><div className="forecast-value">{forecast.poisson_expected_count.toFixed(2)}<small>expected fatal accidents</small></div><div className="comparison-row"><div><span>Observed target</span><b>{forecast.observed_fatal_accidents}</b></div><div><span>Persistence baseline</span><b>{forecast.persistence_baseline}</b></div><div><span>Lag year</span><b>{forecast.last_observed_year}</b></div></div><div className="source-caption">Lag source: {forecast.feature_source_document} · {forecast.feature_source_status}<br />Target source: {forecast.target_source_document} · {forecast.target_source_status}</div><div className="explanation-box"><b>Model explanation</b><p>{forecast.explanation.interpretation}</p>{forecast.explanation.feature_contributions.map(item => <div className="effect-row" key={item.feature}><span>{item.feature.replace('subsidiary__','').replace('prior_count__','')}</span><b>{item.contribution_to_log_expected_count >= 0 ? '+' : ''}{item.contribution_to_log_expected_count.toFixed(3)}</b></div>)}</div><div className="warning-note">{forecast.warning}</div></article> : <article className="india-card empty-result"><div className="empty-icon"><Activity size={26} /></div><h3>Run a supported historical hindcast</h3><p>The app only serves years in the documented chronological test block and requires an exact eligible prior-year record.</p><span>Current-year forecasting is unavailable from the eligible data.</span></article>}
        </div>
      </section>}

      {tab === 'company' && <section className="page-content"><div className="section-intro"><span className="eyebrow">SOURCE-SELECTED PANEL</span><h2>Company-level observations</h2><p>Eight CIL subsidiaries, kept separate from the CIL aggregate.</p></div><article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">FATAL ACCIDENTS</span><h3>{company} · {overview?.panel.first_year}–{overview?.panel.last_year}</h3></div><select value={company} onChange={e => setCompany(e.target.value)}>{(overview?.panel.subsidiaries || []).map(x => <option key={x}>{x}</option>)}</select></div><SeriesChart data={chartData} /></article>
        <article className="india-card table-card"><h3>Selected source rows</h3><div className="table-scroll"><table><thead><tr><th>Year</th><th>Fatal accidents</th><th>Source</th><th>Verification / status</th><th>Issue note</th></tr></thead><tbody>{series?.records?.map(r => <tr key={r.reporting_year}><td>{r.reporting_year}</td><td><b>{r.fatal_accidents}</b></td><td>{r.source_document}<br /><small>{r.source_table} · {r.printed_page}</small></td><td>{r.source_verification}<br /><small>{r.reporting_status}</small></td><td>{r.source_issue_note || '—'}</td></tr>)}</tbody></table></div></article>
      </section>}

      {tab === 'mines' && <section className="page-content"><div className="section-intro"><span className="eyebrow">LOK SABHA QUESTION 181</span><h2>Mine-wise accident records</h2><p>Separate descriptive dataset · source-reported event measures, not a complete risk-set roster.</p></div><div className="filter-row"><select value={mineYear} onChange={e => setMineYear(e.target.value)}><option value="">All years</option>{[2020,2021,2022,2023,2024].map(y => <option key={y}>{y}</option>)}</select><div className="search-control"><Search size={16}/><input value={mineQuery} onChange={e => setMineQuery(e.target.value)} onKeyDown={e => e.key === 'Enter' && setMineSearch(mineQuery)} placeholder="Search mine name, then press Enter"/><button onClick={() => setMineSearch(mineQuery)}>Search</button></div><span>{mineCount} matching records · showing up to 100</span></div><article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Year</th><th>State</th><th>Mine name as reported</th><th>Fatal accidents</th><th>Fatalities</th><th>Serious injuries<br/>fatal events</th><th>Serious accidents</th><th>Serious injuries<br/>serious events</th><th>Source page</th></tr></thead><tbody>{mineRows.map((r,i) => <tr key={`${r.year}-${r.state}-${r.mine_name}-${i}`}><td>{r.year}{r.data_status === 'provisional' && <small className="provisional"> provisional</small>}</td><td>{r.state}</td><td>{r.mine_name}</td><td>{r.fatal_accidents}</td><td>{r.fatalities}</td><td>{r.serious_injuries_fatal_accidents}</td><td>{r.serious_accidents}</td><td>{r.serious_injuries_serious_accidents}</td><td>{r.source_pdf_page}</td></tr>)}</tbody></table></div></article><p className="small-note">Rows absent from this accident annexure are not interpreted as zero. Source footnotes and the original PDF are retained in the project files.</p></section>}

      {tab === 'methods' && <section className="page-content"><div className="section-intro"><span className="eyebrow">PROVENANCE · MODEL DESIGN · LIMITS</span><h2>Methods and sources</h2><p>Only Indian coal safety records feed this capstone demonstration.</p></div><div className="content-grid method-grid"><article className="india-card"><span className="eyebrow">PREDICTION DESIGN</span><h3>One-year fatal-accident hindcast</h3><dl><dt>Unit</dt><dd>CIL subsidiary × calendar year; eight CIL subsidiaries; aggregates excluded.</dd><dt>Target</dt><dd>Fatal accidents, an event count. Fatalities, serious accidents and injuries remain separate.</dd><dt>Features</dt><dd>Subsidiary identity and the immediately preceding eligible year's fatal-accident count.</dd><dt>Data</dt><dd>110 policy-eligible target rows; 87 exact adjacent-year samples.</dd><dt>Split</dt><dd>Train target years 2000–2006 (52 samples); test 2007–2009 (23 samples).</dd><dt>Preprocessing</dt><dd>One-hot subsidiary and standardization fit on training data only.</dd><dt>Models</dt><dd>Persistence, training-period mean, and pooled Poisson regression.</dd></dl></article><article className="india-card"><span className="eyebrow">EXPLORATORY EVALUATION</span><h3>Historical test metrics</h3>{modelInfo?.metrics?.map(m => <div className="metric-row" key={m.model}><b>{m.model}</b><span>MAE {m.mae.toFixed(2)} · RMSE {m.rmse.toFixed(2)}</span><small>Mean Poisson deviance {m.mean_poisson_deviance.toFixed(2)} · n={m.n_test_observations}</small></div>)}<div className="warning-note">This is one small retrospective block. It does not establish current-year or operational forecast performance. Lag publication-time availability is unverified.</div></article></div><article className="india-card sources-card"><span className="eyebrow">PRIMARY SOURCES</span><h3>Indian source register</h3><ul><li><b>DGMS and Ministry of Coal source editions</b> — each eligible target retains its document, edition, table, page, URL and status in the target table.</li><li><b>Lok Sabha Question 181 annexure</b> — 502 mine/state/year rows, five measures separately preserved. <a href="https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals" target="_blank" rel="noreferrer">Official PDF</a></li></ul></article><article className="india-card limitations-card"><span className="eyebrow">LIMITATIONS THAT MATTER</span><h3>What this system cannot claim</h3><ul><li>No mine-level risk model: no complete operating-mine roster, verified zero-event mine-years, or aligned mine exposure.</li><li>The current eligible target has no observations after 2020; no current-year forecast is offered.</li><li>Eight subsidiaries are repeated entities, and the 23-row test block is small.</li><li>Lagged-source publication dates are not established, so operational point-in-time availability is unverified.</li><li>Coefficient explanations are model contributions, not SHAP and not causal effects.</li></ul></article></section>}
      <footer className="india-footer">MineSight · Indian-only research prototype · Source records remain separate by observation level · Historical hindcasts only; not for operational safety decisions.</footer>
    </main>
  </div>;
}

function SeriesChart({ data }) {
  return <div className="chart-wrap">{data.length ? <ResponsiveContainer width="100%" height="100%"><LineChart data={data} margin={{ top: 10, right: 14, left: 0, bottom: 0 }}><CartesianGrid strokeDasharray="3 4" stroke="#243341"/><XAxis dataKey="year" tick={{ fill: '#8fa4b5', fontSize: 11 }} tickLine={false}/><YAxis allowDecimals={false} tick={{ fill: '#8fa4b5', fontSize: 11 }} tickLine={false} axisLine={false}/><Tooltip contentStyle={{ background: '#101a24', border: '1px solid #2a3c4b', borderRadius: 10 }}/><Line type="monotone" connectNulls={false} dataKey="count" name="Fatal accidents" stroke="#60d6b0" strokeWidth={2.5} dot={{ r: 3, fill: '#60d6b0' }} activeDot={{ r: 5 }}/></LineChart></ResponsiveContainer> : <div className="chart-empty">Select a subsidiary to load its eligible source-selected series.</div>}</div>;
}

export default App;
