import { useEffect, useMemo, useState } from 'react';
import { Activity, BarChart3, Database, FileCheck2, Gauge, History, Search, AlertTriangle, Scale, TrendingUp, ListTree, Brain, Info, FlaskConical, LogOut, UserRound, ChevronRight } from 'lucide-react';
import { Bar, BarChart, CartesianGrid, ErrorBar, Legend, Line, LineChart, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import './IndiaApp.css';
import LoginPage from './LoginPage.jsx';
import { apiFetch, getToken, setToken, SIGNED_OUT_EVENT } from './session.js';

const API = '/api/india';
const SUBS = ['BCCL','CCL','ECL','MCL','NCL','NEC','SECL','WCL'];
const HINDCAST_YEARS = [2013, 2014, 2015, 2016];
const OUTLOOK_YEARS = [2023, 2024, 2025, 2026];
const SHAP_YEARS = [2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013, 2012, 2011, 2010];
const BENCHMARK = 'Rolling 3-year mean';
const PRIMARY = 'GLM offset: subsidiary effects';
// [key, label, icon, one-line description shown under the page title]
const NAV = [
  ['Safety dashboard', [
    ['overview','Overview',BarChart3,'Summary of the verified Indian fatal-accident record'],
    ['outlook','Risk Prediction',TrendingUp,'Expected fatal accidents for each subsidiary, likely ranges and likely causes'],
    ['risk','Risk Profile',Gauge,'Which subsidiaries have more fatal accidents for the amount of work done'],
    ['causes','Accident Causes',ListTree,'What caused fatal and serious accidents, from DGMS enquiries'],
    ['shap','Explainable AI',Brain,'How the machine-learning model arrives at a prediction (SHAP)'],
    ['stats','Statistical Analysis',FlaskConical,'Seven hypotheses about safety risk, tested with statistical tests'],
  ]],
  ['Research & data', [
    ['hindcast','Back-test 2013–2016',History,'How the exposure model would have performed on past years'],
    ['scenario','Exposure Scenario',Scale,'Expected fatal accidents for a chosen amount of work'],
    ['company','Subsidiary Data',Database,'Year-by-year verified record for each subsidiary'],
    ['mines','Mine Records',Activity,'Mine-wise accident listings from Parliament answers'],
    ['methods','Methods & Sources',FileCheck2,'Models, evaluation results, key terms and data sources'],
  ]],
];
const TABS = NAV.flatMap(([, items]) => items);
const KEY_TERMS = [
  ['Fatal accident','An accident in which at least one person died. One accident can cause several deaths (fatalities); the two are counted separately.'],
  ['Subsidiary-year','One Coal India subsidiary in one calendar year, e.g. SECL in 2021. This is the unit the app analyses.'],
  ['Eligible / verified','A value that passed the project\'s source-selection rules. Years that did not are left blank, never counted as zero.'],
  ['Manshifts','Total shifts worked by all employees in a year. Used as the amount of work, so subsidiaries of different size can be compared fairly.'],
  ['3-year average','The prediction method used: the mean of the last three verified years. It was the most accurate method in testing.'],
  ['Poisson range','The likely spread of a count of rare events around its expected value. A 90% range should contain the real count about 9 years in 10.'],
  ['Typical error (MAE)','Mean absolute error: how many accidents past predictions missed by, on average.'],
  ['Bias','Average of predicted minus actual. Positive means predictions ran high.'],
  ['Calibration','Checks that ranges are honest: a 90% range should contain about 90% of real outcomes.'],
  ['Hindcast / back-test','Predicting past years using only data from before them, then comparing with what happened.'],
  ['SHAP','A method that splits one ML prediction into the push from each input. It explains the model, not the causes of accidents.'],
];
const COMPARE_COLORS = { 'above CIL average':'#b42318', 'below CIL average':'#2e7d4f', 'not distinguishable from CIL average':'#5f6b7a' };
const TREND_COLORS = ['#1f5f9e', '#b45309', '#2e7d4f', '#7a3e9d'];
const TIP = { background:'#ffffff', border:'1px solid #cfd6de', borderRadius:4, color:'#1f2937' };
const AXIS = { fill:'#5f6b7a', fontSize:11 };

const get = path => apiFetch(`${API}${path}`);
const post = (path, body) => apiFetch(`${API}${path}`, { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body) });
const fmt = (v, d = 2) => (v === null || v === undefined ? '—' : Number(v).toFixed(d));

function MetricCard({ label, value, note, color }) {
  return <article className="india-card metric-card"><span>{label}</span><strong style={color?{color}:{}}>{value}</strong>{note && <small>{note}</small>}</article>;
}

function Notice({ children }) {
  return <div className="notice"><AlertTriangle size={14}/><span>{children}</span></div>;
}

const fmtP = p => (p === null || p === undefined ? '—' : p < 0.0001 ? '< 0.0001' : Number(p).toFixed(4));
const pText = p => (p !== null && p < 0.0001 ? 'p < 0.0001' : `p = ${fmtP(p)}`);

// Chart or table supporting one hypothesis.
function HypothesisDetail({ h }) {
  const d = h.details;
  if (h.id === 'H1') {
    const byYear = {};
    d.series.forEach(r => { byYear[r.year] = { ...(byYear[r.year] || { year: r.year }), [r.measure]: r.value }; });
    return <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><LineChart data={Object.values(byYear)} margin={{top:10,right:14,left:0,bottom:0}}>
      <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis dataKey="year" tick={AXIS}/><YAxis yAxisId="f" tick={AXIS} axisLine={false} tickLine={false}/><YAxis yAxisId="s" orientation="right" tick={AXIS} axisLine={false} tickLine={false}/>
      <Tooltip contentStyle={TIP}/><Legend wrapperStyle={{fontSize:12}}/>
      <Line yAxisId="f" dataKey="fatal_accidents" name="Fatal accidents (left)" stroke="#b42318" strokeWidth={2} dot={{r:3}} connectNulls={false} isAnimationActive={false}/>
      <Line yAxisId="s" dataKey="serious_accidents" name="Serious accidents (right)" stroke="#1f5f9e" strokeWidth={2} dot={{r:3}} connectNulls={false} isAnimationActive={false}/>
    </LineChart></ResponsiveContainer></div>;
  }
  if (h.id === 'H4' || h.id === 'H7') {
    const data = d.rows.map(r => ({ name: r.label, Fatal: r.fatal_pct, Serious: r.serious_pct }));
    return <div className={`chart-wrap ${h.id === 'H4' ? 'tall' : ''}`}><ResponsiveContainer width="100%" height="100%"><BarChart data={data} layout="vertical" margin={{top:10,right:30,left:30,bottom:10}}>
      <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis type="number" tick={AXIS} unit="%"/><YAxis type="category" dataKey="name" tick={AXIS} width={120}/>
      <Tooltip contentStyle={TIP} formatter={v => `${v}%`}/><Legend wrapperStyle={{fontSize:12}}/>
      <Bar dataKey="Fatal" name="% of fatal accidents" fill="#b42318" isAnimationActive={false}/><Bar dataKey="Serious" name="% of serious accidents" fill="#1f5f9e" isAnimationActive={false}/>
    </BarChart></ResponsiveContainer></div>;
  }
  if (h.id === 'H5') return <div className="table-scroll"><table><thead><tr><th>3-year average versus</th><th>Its MAE</th><th>3-year MAE</th><th>Lower error</th><th>Normality (Shapiro-Wilk p)</th><th>Test</th><th>p</th></tr></thead>
    <tbody>{d.comparisons.map(c => <tr key={c.versus}><td>{c.versus}</td><td>{c.mae_versus}</td><td>{c.mae_3yr}</td><td>{c.pct_lower_error}%</td><td>{c.shapiro_p}</td><td>{c.test}</td><td>{fmtP(c.p_value)}</td></tr>)}</tbody></table></div>;
  if (h.id === 'H6') return <div className="table-scroll"><table><thead><tr><th>Range</th><th>Outcomes inside</th><th>Coverage</th><th>95% interval of coverage</th><th>p (calibrated?)</th></tr></thead>
    <tbody>{d.levels.map(l => <tr key={l.nominal}><td>{l.nominal * 100}%</td><td>{l.inside} / {l.n}</td><td>{Math.round(l.coverage * 100)}%</td><td>{Math.round(l.ci95[0] * 100)}–{Math.round(l.ci95[1] * 100)}%</td><td>{fmtP(l.p_value)}</td></tr>)}</tbody></table></div>;
  if (h.id === 'H2') return <div className="table-scroll"><table><thead><tr><th>Subsidiary</th><th>Fatal accidents</th><th>Manshifts (M)</th><th>Rate</th><th>vs CIL rate</th></tr></thead>
    <tbody>{d.rates.map(r => <tr key={r.subsidiary}><td><b>{r.subsidiary}</b></td><td>{r.fatal_accidents}</td><td>{r.manshifts_million}</td><td>{r.rate}</td><td>{r.rate_ratio}×</td></tr>)}</tbody></table></div>;
  return null;
}

// Plain-language headline for a page.
function Summary({ children }) {
  return <div className="summary-box"><Info size={16}/><div><b className="summary-title">Summary</b><p>{children}</p></div></div>;
}

const joinNames = names => names.length < 2 ? names.join('') : `${names.slice(0, -1).join(', ')} and ${names[names.length - 1]}`;

function Dashboard({ user, onSignOut }) {
  const [tab, setTab] = useState('overview');
  const [overview, setOverview] = useState(null);
  const [modelInfo, setModelInfo] = useState(null);
  const [profile, setProfile] = useState(null);
  const [hindcastRows, setHindcastRows] = useState([]);
  const [sources, setSources] = useState(null);
  const [company, setCompany] = useState('BCCL');
  const [series, setSeries] = useState(null);
  const [hcSub, setHcSub] = useState('SECL');
  const [hcYear, setHcYear] = useState(2015);
  const [hindcast, setHindcast] = useState(null);
  const [scSub, setScSub] = useState('ECL');
  const [scMs, setScMs] = useState(17);
  const [scenario, setScenario] = useState(null);
  const [olYear, setOlYear] = useState(2023);
  const [outlook, setOutlook] = useState(null);
  const [fcSub, setFcSub] = useState('CIL');
  const [futureCauses, setFutureCauses] = useState(null);
  const [causeTrends, setCauseTrends] = useState(null);
  const [hyp, setHyp] = useState(null);
  const [cSub, setCSub] = useState('CIL');
  const [cTable, setCTable] = useState('fatal');
  const [causes, setCauses] = useState(null);
  const [shapGlobal, setShapGlobal] = useState(null);
  const [sSub, setSSub] = useState('SECL');
  const [sYear, setSYear] = useState(2023);
  const [shapX, setShapX] = useState(null);
  const [mineRows, setMineRows] = useState([]);
  const [mineCount, setMineCount] = useState(0);
  const [mineYear, setMineYear] = useState('');
  const [mineQuery, setMineQuery] = useState('');
  const [mineSearch, setMineSearch] = useState('');
  const [status, setStatus] = useState('Loading…');
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([get('/overview'), get('/model-info'), get('/risk-profile'), get('/hindcast-results'), get('/source-info')])
      .then(([o, m, p, h, s]) => { setOverview(o); setModelInfo(m); setProfile(p); setHindcastRows(h.records); setSources(s); setStatus('Indian data loaded'); })
      .catch(e => { setError(e.message); setStatus('Backend unavailable'); });
  }, []);

  useEffect(() => {
    if (tab !== 'company') return;
    get(`/company-series?subsidiary=${company}`).then(setSeries).catch(e => setError(e.message));
  }, [tab, company]);

  useEffect(() => {
    if (tab !== 'mines') return;
    const params = new URLSearchParams({ limit: '100' });
    if (mineYear) params.set('year', mineYear);
    if (mineSearch.trim()) params.set('search', mineSearch.trim());
    get(`/mine-records?${params}`).then(d => { setMineRows(d.records); setMineCount(d.total); }).catch(e => setError(e.message));
  }, [tab, mineYear, mineSearch]);

  useEffect(() => {
    if (tab !== 'outlook') return;
    setOutlook(null);
    get(`/outlook?target_year=${olYear}`).then(setOutlook).catch(e => setError(e.message));
  }, [tab, olYear]);

  useEffect(() => {
    if (tab !== 'outlook') return;
    if (!causeTrends) get('/cause-trends').then(setCauseTrends).catch(e => setError(e.message));
    setFutureCauses(null);
    get(`/future-causes?target_year=${olYear}&subsidiary=${fcSub}`).then(setFutureCauses).catch(e => setError(e.message));
  }, [tab, olYear, fcSub]);

  useEffect(() => {
    if (tab !== 'stats' || hyp) return;
    get('/hypotheses').then(setHyp).catch(e => setError(e.message));
  }, [tab, hyp]);

  useEffect(() => {
    if (tab !== 'causes') return;
    setCauses(null);
    get(`/causes?subsidiary=${cSub}&table=${cTable}`).then(setCauses).catch(e => setError(e.message));
  }, [tab, cSub, cTable]);

  useEffect(() => {
    if (tab !== 'shap') return;
    if (!shapGlobal) get('/shap/global').then(setShapGlobal).catch(e => setError(e.message));
    setShapX(null); setError('');
    get(`/shap?subsidiary=${sSub}&year=${sYear}`).then(setShapX).catch(e => setError(e.message));
  }, [tab, sSub, sYear]);

  async function runHindcast() {
    setError(''); setHindcast(null);
    try { setHindcast(await post('/hindcast', { subsidiary: hcSub, forecast_year: Number(hcYear) })); } catch (e) { setError(e.message); }
  }
  async function runScenario() {
    setError(''); setScenario(null);
    try { setScenario(await post('/exposure-scenario', { subsidiary: scSub, manshifts_million: Number(scMs) })); } catch (e) { setError(e.message); }
  }

  const yearly = useMemo(() => overview?.yearly || [], [overview]);
  const run7 = overview?.panel?.longest_run_7_or_more?.length === 2 ? overview.panel.longest_run_7_or_more : null;
  const countM = useMemo(() => Object.fromEntries((overview?.headline?.count_models_2010_2022 || []).map(h => [h.model, h])), [overview]);
  const expoM = useMemo(() => Object.fromEntries((overview?.headline?.exposure_models_2013_2016 || []).map(h => [h.model, h])), [overview]);
  const futureChart = useMemo(() => (futureCauses?.causes || []).map(c => ({ name: c.label, expected: c.expected_fatal_accidents })), [futureCauses]);
  const trendLabels = useMemo(() => (causeTrends?.trends || []).slice(0, 4).map(t => t.label), [causeTrends]);
  const causeChart = useMemo(() => (causes?.causes || []).map(c => ({ name: c.label, accidents: c.accidents })), [causes]);
  const shapChart = useMemo(() => (shapX?.contributions || []).map(c => ({ name: c.label, value: c.contribution })), [shapX]);
  const outlookChart = useMemo(() => (outlook?.subsidiaries || []).filter(s => s.status === 'ok').map(s => ({
    name: s.subsidiary, expected: s.expected_fatal_accidents,
    err: [s.expected_fatal_accidents - s.range_90pct[0], s.range_90pct[1] - s.expected_fatal_accidents],
  })), [outlook]);

  const rateData = useMemo(() => (profile?.subsidiaries || []).map(s => ({
    name: s.subsidiary, rate: s.rate_per_million_manshifts,
    err: [s.rate_per_million_manshifts - s.ci95_low, s.ci95_high - s.rate_per_million_manshifts],
    comparison: s.comparison,
  })), [profile]);

  const hindcastChart = useMemo(() => {
    const byYear = {};
    hindcastRows.filter(r => r.subsidiary === hcSub).forEach(r => {
      byYear[r.year] = byYear[r.year] || { year: r.year, actual: r.actual };
      byYear[r.year][r.model] = r.predicted;
    });
    return Object.values(byYear).sort((a, b) => a.year - b.year);
  }, [hindcastRows, hcSub]);

  // One point per calendar year so missing years break the line instead of being bridged.
  const seriesChart = useMemo(() => {
    const recs = (series?.records || []).filter(r => r.fatal_accidents !== null);
    if (!recs.length) return [];
    const byYear = Object.fromEntries(recs.map(r => [r.year, r]));
    const years = recs.map(r => r.year);
    const out = [];
    for (let y = Math.min(...years); y <= Math.max(...years); y++) {
      out.push({ year: y, fatal_accidents: byYear[y]?.fatal_accidents ?? null, rate: byYear[y]?.fatal_accidents_per_million_manshifts ?? null });
    }
    return out;
  }, [series]);

  const page = TABS.find(([k]) => k === tab);
  const okOutlook = (outlook?.subsidiaries || []).filter(s => s.status === 'ok').sort((a, b) => b.expected_fatal_accidents - a.expected_fatal_accidents);
  const noOutlook = (outlook?.subsidiaries || []).filter(s => s.status !== 'ok').map(s => s.subsidiary);
  const byComparison = c => (profile?.subsidiaries || []).filter(s => s.comparison === c).map(s => s.subsidiary);
  const topShap = [...(shapX?.contributions || [])].sort((a, b) => Math.abs(b.contribution) - Math.abs(a.contribution))[0];

  return <div className="india-shell">
    <aside className="india-sidebar">
      <div className="brand-lockup"><div className="brand-mark">M</div><div><b>MineSight</b><small>Coal Mine Safety</small></div></div>
      <nav>{NAV.map(([group, items]) => <div key={group} className="nav-group"><span className="nav-heading">{group}</span>
        {items.map(([key, label, Icon]) => <button key={key} className={tab===key?'active':''} onClick={()=>{ setTab(key); setError(''); }}><Icon size={18}/>{label}</button>)}</div>)}</nav>
      <div className="sidebar-status"><div className={`status-dot ${overview ? 'ok' : ''}`}/>{status}</div>
    </aside>
    <main className="india-main">
      <header className="page-header"><div><h1>{page?.[1]}</h1><p className="page-sub">{page?.[3]}</p></div>
        <div className="header-right">{error && <div className="error-bar" onClick={()=>setError('')}><AlertTriangle size={14}/>{error}</div>}
          <div className="user-chip"><UserRound size={16}/><span>{user.name}</span></div>
          <button className="signout" onClick={onSignOut}><LogOut size={15}/>Sign out</button></div></header>

      {tab === 'overview' && overview && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">INDIAN COAL MINE SAFETY · CIL SUBSIDIARIES</span></div>
        <article className="india-card start-card"><span className="eyebrow">START HERE</span><h3>What you can do in MineSight</h3>
          <div className="start-grid">{NAV[0][1].slice(1).map(([key, label, Icon, desc]) => <button key={key} onClick={()=>setTab(key)}><Icon size={18}/><span><b>{label}</b><small>{desc}</small></span><ChevronRight size={16}/></button>)}</div>
          <p className="small-note">Research & data pages (sidebar) hold the back-tests, the full data and the sources behind every number. New to the terms? See Key terms under Methods & Sources.</p></article>
        <div className="metric-grid">
          <MetricCard label="Eligible subsidiary-years" value={overview.panel.rows} note={`${overview.panel.first_year}–${overview.panel.last_year}, verified DGMS data`}/>
          <MetricCard label="Continuous coverage" value={run7 ? `${run7[1] - run7[0] + 1} yrs` : '—'} note={run7 ? `${run7[0]}–${run7[1]}, at least 7 of 8 subsidiaries` : 'coverage not available'}/>
          <MetricCard label="3-year average MAE" value={fmt(countM[BENCHMARK]?.mae)} note={`best on 2010–2022 · ML ${fmt(countM['Gradient Boosting']?.mae)} · persistence ${fmt(countM['Persistence (prior year)']?.mae)}`} color="#2e7d4f"/>
          <MetricCard label="Exposure model MAE" value={fmt(expoM[PRIMARY]?.mae)} note={`2013–2016 · 3-year average ${fmt(expoM[BENCHMARK]?.mae)}`}/>
        </div>
        <div className="chart-grid">
          <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">TREND</span><h3>Fatal accidents, all CIL subsidiaries</h3></div></div>
            <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><LineChart data={yearly} margin={{top:10,right:14,left:0,bottom:0}}><CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis dataKey="reporting_year" tick={AXIS} tickLine={false}/><YAxis allowDecimals={false} tick={AXIS} tickLine={false} axisLine={false}/><Tooltip contentStyle={TIP}/><Line type="monotone" dataKey="fatal_accidents" name="Fatal accidents" stroke="#b42318" strokeWidth={2.5} dot={{r:3}} connectNulls={false}/></LineChart></ResponsiveContainer></div>
            <p className="small-note">Totals are drawn only for years where all eight subsidiaries are eligible. Gaps are years with incomplete eligible data, not zero accidents.</p>
          </article>
          <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">COVERAGE</span><h3>Eligible subsidiaries per year</h3></div></div>
            <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><BarChart data={yearly} margin={{top:10,right:14,left:0,bottom:0}}><CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis dataKey="reporting_year" tick={AXIS}/><YAxis domain={[0,8]} ticks={[0,2,4,6,8]} tick={AXIS} tickLine={false} axisLine={false}/><Tooltip contentStyle={TIP}/><Bar dataKey="subsidiaries" name="Eligible subsidiaries" fill="#1f5f9e" radius={[4,4,0,0]}/></BarChart></ResponsiveContainer></div>
            <p className="small-note">{overview.panel.admitted_by.amendment_A1} rows (2010–2015) from DGMS Statistics of Mines (Amendment A1); {overview.panel.admitted_by.amendment_A2 + overview.panel.admitted_by.amendment_A2_supersedes_v1} rows (2016–2022) from DGMS SANKET (Amendment A2); {overview.panel.admitted_by.v1_rules} from the original eligibility rules.</p>
          </article>
        </div>
      </section>}

      {tab === 'risk' && profile && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">EXPLAINABLE RISK · EXPOSURE-ADJUSTED</span><h2>Fatal accidents per million manshifts</h2>
          <p>{profile.period}. CIL average: <b>{fmt(profile.cil_rate_per_million_manshifts, 3)}</b>. Bars show each subsidiary's rate with its 95% interval.</p></div>
        <Summary>
          This page compares subsidiaries <b>fairly</b>, by counting fatal accidents per million manshifts worked, so a large subsidiary is not ranked worse just for being large.
          {byComparison('above CIL average').length > 0 && <> Clearly <b>above</b> the CIL average: {joinNames(byComparison('above CIL average'))}.</>}
          {byComparison('below CIL average').length > 0 && <> Clearly <b>below</b>: {joinNames(byComparison('below CIL average'))}.</>}
          {' '}The rest cannot be told apart from the average with this much data.
        </Summary>
        <article className="india-card chart-card"><div className="chart-wrap tall"><ResponsiveContainer width="100%" height="100%">
          <BarChart data={rateData} layout="vertical" margin={{top:28,right:30,left:10,bottom:10}}>
            <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis type="number" tick={AXIS} domain={[0, 2.6]}/><YAxis type="category" dataKey="name" tick={AXIS} width={50}/>
            <Tooltip contentStyle={TIP} formatter={v => (Array.isArray(v) ? v : fmt(v, 3))}/>
            <ReferenceLine x={profile.cil_rate_per_million_manshifts} stroke="#b45309" strokeDasharray="4 3" label={{ value:'CIL average', fill:'#b45309', fontSize:11, position:'top' }}/>
            <Bar dataKey="rate" name="Rate per million manshifts" radius={[0,4,4,0]} isAnimationActive={false}
              shape={props => <rect x={props.x} y={props.y} width={props.width} height={props.height} rx={4} fill={COMPARE_COLORS[props.payload.comparison]}/>}>
              <ErrorBar dataKey="err" width={6} strokeWidth={1.5} stroke="#1f2937" direction="x"/>
            </Bar>
          </BarChart></ResponsiveContainer></div>
          <div className="legend-row">{Object.entries(COMPARE_COLORS).map(([k,c]) => <span key={k}><i style={{background:c}}/>{k}</span>)}</div>
        </article>
        <article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Subsidiary</th><th>Fatal accidents</th><th>Manshifts (M)</th><th>Rate</th><th>95% interval</th><th>Rate ratio</th><th>Comparison</th></tr></thead>
          <tbody>{profile.subsidiaries.map(s => <tr key={s.subsidiary}><td><b>{s.subsidiary}</b></td><td>{s.fatal_accidents}</td><td>{fmt(s.manshifts_million,1)}</td><td>{fmt(s.rate_per_million_manshifts,3)}</td><td>{fmt(s.ci95_low,3)}–{fmt(s.ci95_high,3)}</td><td>{fmt(s.rate_ratio_vs_all_cil)}×</td><td style={{color:COMPARE_COLORS[s.comparison]}}>{s.comparison}</td></tr>)}</tbody></table></div>
          <p className="small-note">{profile.method} {profile.interpretation}</p></article>
      </section>}

      {tab === 'outlook' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">RISK PREDICTION · CALIBRATED</span><h2>Expected fatal accidents per subsidiary</h2>
          <p>{outlook ? outlook.method : 'Loading…'}</p></div>
        {outlook && okOutlook.length > 0 && <Summary>
          For {outlook.target_year}, the highest expected risk is <b>{okOutlook[0].subsidiary}</b>: about <b>{fmt(okOutlook[0].expected_fatal_accidents,0)}</b> fatal accidents, likely between {okOutlook[0].range_90pct[0]} and {okOutlook[0].range_90pct[1]}.
          {okOutlook.length > 1 && <> Next is {okOutlook[1].subsidiary} (about {fmt(okOutlook[1].expected_fatal_accidents,0)}).</>} Each number is the average of the subsidiary's last three verified years
          {noOutlook.length > 0 && <>; {joinNames(noOutlook)} {noOutlook.length > 1 ? 'are' : 'is'} not predicted because there is too little verified data</>}.
        </Summary>}
        <Notice>Built only from verified data up to {outlook?.data_end_year ?? '2022'}. Decision support at subsidiary level, not a safety rating and not a substitute for professional safety assessment.</Notice>
        <div className="predict-controls">
          <label>Prediction year <select value={olYear} onChange={e=>setOlYear(Number(e.target.value))}>{OUTLOOK_YEARS.map(y=><option key={y}>{y}</option>)}</select></label>
        </div>
        {outlook && <>
          <div className="metric-grid">
            <MetricCard label="Years ahead of the data" value={outlook.horizon_years} note={`verified data ends in ${outlook.data_end_year}; the further ahead, the less certain`}/>
            <MetricCard label="Typical error at this distance" value={`±${fmt(outlook.evidence.historical_mae_at_this_horizon,1)}`} note="past predictions this far ahead missed by about this many accidents (2010–2022 back-test)"/>
            <MetricCard label="90% ranges held" value={`${Math.round((outlook.evidence.interval_calibration.find(c => c.nominal === 0.9)?.actual_coverage ?? 0) * 100)}%`} note="of past outcomes fell inside the 90% range, so the ranges can be trusted" color="#2e7d4f"/>
            <MetricCard label="Average bias" value={`+${fmt(outlook.evidence.average_bias,1)}`} note="predictions ran this much too high on average, because accidents have been falling"/>
          </div>
          <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">{outlook.target_year}</span><h3>Expected fatal accidents with 90% range</h3></div></div>
            <div className="chart-wrap tall"><ResponsiveContainer width="100%" height="100%">
              <BarChart data={outlookChart} margin={{top:20,right:20,left:0,bottom:10}}>
                <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis dataKey="name" tick={AXIS}/><YAxis allowDecimals={false} tick={AXIS} tickLine={false} axisLine={false}/>
                <Tooltip contentStyle={TIP} formatter={v => (Array.isArray(v) ? v : fmt(v,1))}/>
                <Bar dataKey="expected" name="Expected fatal accidents" fill="#1f5f9e" radius={[4,4,0,0]} isAnimationActive={false}>
                  <ErrorBar dataKey="err" width={8} strokeWidth={1.5} stroke="#1f2937"/>
                </Bar>
              </BarChart></ResponsiveContainer></div>
            <p className="small-note">Bar height: expected number of fatal accidents. Line on each bar: 90% range, where the real number should fall about 9 years in 10. Subsidiaries without enough verified years are not shown.</p>
          </article>
          <article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Subsidiary</th><th>Years used</th><th>Values</th><th>Expected</th><th>80% range</th><th>90% range</th></tr></thead>
            <tbody>{outlook.subsidiaries.map(s => <tr key={s.subsidiary}><td><b>{s.subsidiary}</b></td><td>{s.eligible_years_used.join(', ') || '—'}</td><td>{s.values_used ? s.values_used.join(', ') : '—'}</td>
              <td>{s.status === 'ok' ? fmt(s.expected_fatal_accidents,1) : 'insufficient data'}</td><td>{s.range_80pct ? `${s.range_80pct[0]}–${s.range_80pct[1]}` : '—'}</td><td>{s.range_90pct ? `${s.range_90pct[0]}–${s.range_90pct[1]}` : '—'}</td></tr>)}</tbody></table></div>
            <ul className="plain-list">{outlook.caveats.map(c => <li key={c}>{c}</li>)}</ul></article>

          <div className="section-intro section-break"><span className="eyebrow">FUTURE RISK BY CAUSE · {outlook.target_year}</span><h2>Where the expected accidents are likely to come from</h2>
            <p>The expected fatal accidents above, split by the accident causes DGMS recorded for each subsidiary in 2016–2022.</p></div>
          <div className="predict-controls">
            <label>Company <select value={fcSub} onChange={e=>setFcSub(e.target.value)}><option value="CIL">All CIL subsidiaries</option>{SUBS.map(s=><option key={s}>{s}</option>)}</select></label>
          </div>
          {futureCauses?.status === 'insufficient data' && <Notice>{futureCauses.note}</Notice>}
          {futureCauses?.status === 'ok' && <>
            <Summary>
              Of about <b>{fmt(futureCauses.expected_fatal_accidents,0)}</b> fatal accidents expected {fcSub === 'CIL' ? 'across CIL' : `in ${fcSub}`} in {futureCauses.target_year}, the most are likely from <b>{futureCauses.causes[0].label}</b> (about {fmt(futureCauses.causes[0].expected_fatal_accidents,1)})
              {', '}{futureCauses.causes[1].label} (about {fmt(futureCauses.causes[1].expected_fatal_accidents,1)}) and {futureCauses.causes[2].label} (about {fmt(futureCauses.causes[2].expected_fatal_accidents,1)}). These are where prevention effort is likely to matter most.
            </Summary>
            {futureCauses.pattern_uncertain && <Notice>Based on only {futureCauses.past_accidents_used} past fatal accidents, so this split is uncertain.</Notice>}
            <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">{fcSub === 'CIL' ? 'ALL CIL SUBSIDIARIES' : fcSub}</span><h3>Expected fatal accidents by cause, {futureCauses.target_year}</h3></div></div>
              <div className="chart-wrap tall"><ResponsiveContainer width="100%" height="100%">
                <BarChart data={futureChart} layout="vertical" margin={{top:10,right:30,left:30,bottom:10}}>
                  <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis type="number" tick={AXIS}/><YAxis type="category" dataKey="name" tick={AXIS} width={120}/>
                  <Tooltip contentStyle={TIP} formatter={v => fmt(v,1)}/><Bar dataKey="expected" name="Expected fatal accidents" fill="#1f5f9e" radius={[0,4,4,0]} isAnimationActive={false}/>
                </BarChart></ResponsiveContainer></div></article>
            <article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Cause</th><th>Fatal accidents 2016–2022</th><th>Share</th><th>Expected in {futureCauses.target_year}</th><th>Chance of at least one</th></tr></thead>
              <tbody>{futureCauses.causes.map(c => <tr key={c.label}><td><b>{c.label}</b></td><td>{c.past_accidents_2016_2022}</td><td>{c.past_share_pct}%</td><td>{fmt(c.expected_fatal_accidents,1)}</td><td>{c.chance_at_least_one_pct >= 99.5 ? 'over 99%' : `${c.chance_at_least_one_pct}%`}</td></tr>)}</tbody></table></div>
              <p className="small-note">{futureCauses.method}{fcSub === 'CIL' && futureCauses.subsidiaries_included.length < SUBS.length ? ` Not included (no prediction): ${SUBS.filter(s => !futureCauses.subsidiaries_included.includes(s)).join(', ')}.` : ''}</p>
              <ul className="plain-list">{futureCauses.caveats.map(c => <li key={c}>{c}</li>)}</ul></article>
          </>}

          {causeTrends && <>
            <div className="section-intro section-break"><span className="eyebrow">CAUSE TRENDS · ALL CIL · 2016–2022</span><h2>Which causes are rising or falling?</h2>
              <p>Average fatal accidents per year in 2016–2018 compared with 2020–2022, for all CIL subsidiaries together.</p></div>
            {causeTrends.trends.some(t => t.direction !== 'no clear change') && <Summary>
              {causeTrends.trends.filter(t => t.direction !== 'no clear change').map(t => `Accidents from ${t.label} are clearly ${t.direction} (${t.avg_2016_2018} a year in 2016–2018, ${t.avg_2020_2022} in 2020–2022)`).join('; ')}.
              {' '}For the other causes the change is too small to be sure with seven years of data.
            </Summary>}
            <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">FOUR MOST COMMON CAUSES</span><h3>Fatal accidents per year, all CIL</h3></div></div>
              <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><LineChart data={causeTrends.by_year} margin={{top:10,right:14,left:0,bottom:0}}>
                <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis dataKey="year" tick={AXIS} tickLine={false}/><YAxis allowDecimals={false} tick={AXIS} tickLine={false} axisLine={false}/><Tooltip contentStyle={TIP}/><Legend wrapperStyle={{fontSize:12}}/>
                {trendLabels.map((l, i) => <Line key={l} dataKey={l} stroke={TREND_COLORS[i]} strokeWidth={2} dot={{r:3}} isAnimationActive={false}/>)}
              </LineChart></ResponsiveContainer></div></article>
            <article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Cause</th><th>Per year 2016–2018</th><th>Per year 2020–2022</th><th>Trend</th></tr></thead>
              <tbody>{causeTrends.trends.map(t => <tr key={t.label}><td><b>{t.label}</b></td><td>{t.avg_2016_2018}</td><td>{t.avg_2020_2022}</td><td style={{color: t.direction === 'falling' ? '#2e7d4f' : t.direction === 'rising' ? '#b42318' : undefined, fontWeight: t.direction === 'no clear change' ? 400 : 600}}>{t.direction}</td></tr>)}</tbody></table></div>
              <p className="small-note">{causeTrends.method} {causeTrends.caveat}</p></article>
          </>}
        </>}
      </section>}

      {tab === 'causes' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">ACCIDENT CAUSES · DGMS ENQUIRIES · 2016–2022</span><h2>What caused the accidents</h2>
          <p>Causes as classified by DGMS after enquiring into each accident (SANKET cause-wise statements). Use this to see where prevention effort matters most.</p></div>
        <div className="predict-controls">
          <label>Company <select value={cSub} onChange={e=>setCSub(e.target.value)}><option value="CIL">All CIL subsidiaries</option>{SUBS.map(s=><option key={s}>{s}</option>)}</select></label>
          <label>Accident type <select value={cTable} onChange={e=>setCTable(e.target.value)}><option value="fatal">Fatal accidents</option><option value="serious">Serious accidents</option></select></label>
        </div>
        {causes && <>
          {causes.causes[0]?.accidents > 0 && <Summary>
            For {cSub === 'CIL' ? 'all CIL subsidiaries' : cSub}, the most common cause of {cTable} accidents in 2016–2022 was <b>{causes.causes[0].label}</b> ({causes.causes[0].share_pct}% of {causes.total_accidents})
            {causes.causes[1]?.accidents > 0 && <>, followed by {causes.causes[1].label} ({causes.causes[1].share_pct}%)</>}. These are where prevention effort is likely to matter most.
          </Summary>}
          <div className="metric-grid">
            <MetricCard label={`${cTable === 'fatal' ? 'Fatal' : 'Serious'} accidents, 2016–2022`} value={causes.total_accidents} note={cSub === 'CIL' ? 'all eight subsidiaries' : cSub}/>
            <MetricCard label="Top cause" value={causes.causes[0]?.accidents ? causes.causes[0].label : '—'} note={causes.causes[0]?.accidents ? `${causes.causes[0].share_pct}% of accidents` : 'no accidents recorded'} color="#b45309"/>
            <MetricCard label="Opencast" value={causes.by_place.Opencast ?? 0} note="accidents in opencast workings"/>
            <MetricCard label="Below ground" value={causes.by_place.Belowground ?? 0} note={`above ground: ${causes.by_place.Aboveground ?? 0}`}/>
          </div>
          <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">BY CAUSE</span><h3>{cTable === 'fatal' ? 'Fatal' : 'Serious'} accidents by DGMS cause, 2016–2022</h3></div></div>
            <div className="chart-wrap tall"><ResponsiveContainer width="100%" height="100%">
              <BarChart data={causeChart} layout="vertical" margin={{top:10,right:30,left:30,bottom:10}}>
                <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis type="number" allowDecimals={false} tick={AXIS}/><YAxis type="category" dataKey="name" tick={AXIS} width={120}/>
                <Tooltip contentStyle={TIP}/><Bar dataKey="accidents" name="Accidents" fill="#b45309" radius={[0,4,4,0]} isAnimationActive={false}/>
              </BarChart></ResponsiveContainer></div></article>
          <article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Cause</th><th>Accidents</th><th>Share</th><th>{causes.persons_label}</th></tr></thead>
            <tbody>{causes.causes.map(c => <tr key={c.label}><td><b>{c.label}</b></td><td>{c.accidents}</td><td>{c.share_pct}%</td><td>{c.persons}</td></tr>)}</tbody></table></div>
            <p className="small-note">{causes.interpretation} Source: {causes.source}.</p></article>
        </>}
      </section>}

      {tab === 'shap' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">EXPLAINABLE AI · SHAP</span><h2>How the ML model reaches its prediction</h2>
          <p>SHAP splits each Gradient Boosting prediction into the contribution of each input, starting from the model's average.</p></div>
        <Notice>{shapGlobal?.caution || 'SHAP explains the model, not the causes of accidents.'}</Notice>
        {shapGlobal && <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">GLOBAL IMPORTANCE · {shapGlobal.n_explained} PREDICTIONS, {shapGlobal.test_years?.join('–')}</span><h3>Which inputs the model relies on most</h3></div></div>
          <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%">
            <BarChart data={shapGlobal.importance.map(i => ({ name: i.label, value: i.mean_abs_shap }))} layout="vertical" margin={{top:10,right:30,left:40,bottom:10}}>
              <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis type="number" tick={AXIS}/><YAxis type="category" dataKey="name" tick={AXIS} width={220}/>
              <Tooltip contentStyle={TIP} formatter={v => fmt(v,2)}/><Bar dataKey="value" name="Mean |SHAP| (accidents)" fill="#1f5f9e" radius={[0,4,4,0]} isAnimationActive={false}/>
            </BarChart></ResponsiveContainer></div>
          <p className="small-note">Average size of each input's push on the prediction, in fatal accidents. Each year's model was trained only on earlier years.</p></article>}
        <div className="predict-controls">
          <label>Subsidiary <select value={sSub} onChange={e=>setSSub(e.target.value)}>{SUBS.map(s=><option key={s}>{s}</option>)}</select></label>
          <label>Year <select value={sYear} onChange={e=>setSYear(Number(e.target.value))}>{SHAP_YEARS.map(y=><option key={y} value={y}>{y === 2023 ? '2023 (outlook)' : y}</option>)}</select></label>
        </div>
        {shapX && <>
          {topShap && <Summary>
            The model starts from its average of {fmt(shapX.base_value,1)} fatal accidents and ends at <b>{fmt(shapX.prediction,1)}</b> for {shapX.subsidiary} in {shapX.year}.
            The biggest influence was <b>{topShap.label}</b>, which {topShap.contribution >= 0 ? 'raised' : 'lowered'} the prediction by {fmt(Math.abs(topShap.contribution),1)}.
          </Summary>}
          <div className="metric-grid">
            <MetricCard label="Model average (start)" value={fmt(shapX.base_value,2)} note="mean prediction of the model"/>
            <MetricCard label="Model prediction" value={fmt(shapX.prediction,2)} note={`${shapX.subsidiary}, ${shapX.year} · ${shapX.kind}`} color="#1f5f9e"/>
            <MetricCard label="Recorded" value={shapX.actual ?? '—'} note={shapX.actual === null ? 'not yet published' : 'fatal accidents'}/>
          </div>
          <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">THIS PREDICTION</span><h3>Contribution of each input (fatal accidents)</h3></div></div>
            <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%">
              <BarChart data={shapChart} layout="vertical" margin={{top:10,right:30,left:40,bottom:10}}>
                <CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis type="number" tick={AXIS}/><YAxis type="category" dataKey="name" tick={AXIS} width={220}/>
                <ReferenceLine x={0} stroke="#5f6b7a"/><Tooltip contentStyle={TIP} formatter={v => fmt(v,2)}/>
                <Bar dataKey="value" name="Contribution" radius={[0,4,4,0]} isAnimationActive={false}
                  shape={props => <rect x={props.width < 0 ? props.x + props.width : props.x} y={props.y} width={Math.abs(props.width)} height={props.height} rx={4} fill={props.payload.value >= 0 ? '#b42318' : '#2e7d4f'}/>}/>
              </BarChart></ResponsiveContainer></div>
            <div className="table-scroll"><table><thead><tr><th>Input</th><th>Value</th><th>Contribution</th><th>Direction</th></tr></thead>
              <tbody>{shapX.contributions.map(c => <tr key={c.feature}><td>{c.label}</td><td>{c.value ?? '—'}</td><td>{c.contribution >= 0 ? '+' : ''}{fmt(c.contribution,2)}</td><td>{c.contribution >= 0 ? 'raises prediction' : 'lowers prediction'}</td></tr>)}</tbody></table></div>
            <p className="small-note">Model average {fmt(shapX.base_value,2)} + contributions = prediction {fmt(shapX.prediction,2)}. Red raises the prediction, green lowers it. {shapX.caution}</p></article>
        </>}
      </section>}

      {tab === 'stats' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">STATISTICAL ANALYSIS · HYPOTHESIS TESTING</span><h2>What the data supports</h2>
          <p>Seven statements about safety risk, each tested on the verified Indian data with a test chosen to suit the data. A hypothesis is supported when its test is significant at the 5% level after correction for running several tests.</p></div>
        {hyp && <>
          <Summary>
            <b>{hyp.supported} of {hyp.total}</b> hypotheses are supported. Supported: {hyp.hypotheses.filter(h => h.supported).map(h => `${h.id} (${h.title})`).join(', ')}.
            {' '}Not supported: {hyp.hypotheses.filter(h => !h.supported).map(h => `${h.id} (${h.title})`).join(', ')}.
          </Summary>
          <Notice>{hyp.caution}</Notice>
          <article className="india-card table-card"><span className="eyebrow">ALL HYPOTHESES</span><h3>Results at a glance</h3>
            <div className="table-scroll"><table><thead><tr><th></th><th>Hypothesis</th><th>Test</th><th>p-value</th><th>After correction</th><th>Decision</th></tr></thead>
              <tbody>{hyp.hypotheses.map(h => <tr key={h.id}><td><b>{h.id}</b></td><td>{h.title}</td><td>{h.test_short}</td><td>{fmtP(h.p_value)}</td>
                <td>{h.p_holm === null ? 'not corrected (calibration check)' : fmtP(h.p_holm)}</td><td><span className={`badge ${h.supported ? 'badge-yes' : 'badge-no'}`}>{h.decision}</span></td></tr>)}</tbody></table></div>
            <p className="small-note">{hyp.method} H6 checks that the ranges are not miscalibrated, so a large p-value supports it.</p></article>
          <article className="india-card"><span className="eyebrow">HOW TESTS WERE CHOSEN</span><h3>Matching the test to the data</h3>
            <div className="table-scroll"><table><thead><tr><th>Kind of data</th><th>Check first</th><th>Test used</th><th>Used in</th></tr></thead><tbody>
              <tr><td>Paired errors of two methods</td><td>Shapiro-Wilk normality</td><td>Paired t-test if normal, otherwise Wilcoxon signed-rank</td><td>H5</td></tr>
              <tr><td>Short yearly series</td><td>—</td><td>Mann-Kendall trend test (no normality needed)</td><td>H1</td></tr>
              <tr><td>Accident counts</td><td>Overdispersion</td><td>Poisson regression or Poisson rate test</td><td>H1, H2, H3</td></tr>
              <tr><td>Categories (causes, places)</td><td>Expected counts of at least 5</td><td>Chi-square test of independence, Cramér's V</td><td>H4, H7</td></tr>
              <tr><td>Inside / outside a range</td><td>—</td><td>Exact binomial test</td><td>H6</td></tr>
              <tr><td>Several tests together</td><td>—</td><td>Holm correction</td><td>H1–H5, H7</td></tr>
            </tbody></table></div></article>
          {hyp.hypotheses.map(h => <article key={h.id} className="india-card hyp-card">
            <div className="hyp-head"><div><span className="eyebrow">{h.id}</span><h3>{h.title}</h3></div><span className={`badge ${h.supported ? 'badge-yes' : 'badge-no'}`}>{h.decision}</span></div>
            <p className="hyp-statement">{h.statement}</p>
            <dl className="hyp-dl">
              <dt>Null hypothesis (H0)</dt><dd>{h.h0}</dd>
              <dt>Alternative (H1)</dt><dd>{h.h1}</dd>
              <dt>Data</dt><dd>{h.data}</dd>
              <dt>Test</dt><dd>{h.test}</dd>
              <dt>Why this test</dt><dd>{h.test_reason}</dd>
              <dt>Result</dt><dd>{h.statistic}; {pText(h.p_value)}{h.p_holm !== null && <>; after correction {pText(h.p_holm)}</>}</dd>
              <dt>Effect</dt><dd>{h.effect}</dd>
              <dt>What it means</dt><dd><b>{h.meaning}</b></dd>
            </dl>
            <HypothesisDetail h={h}/>
          </article>)}
          <p className="small-note">Results: {hyp.source}. Script: ml/analysis/hypothesis_tests.py.</p>
        </>}
      </section>}

      {tab === 'hindcast' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">RETROSPECTIVE HINDCAST</span><h2>How well would the model have done?</h2>
          <p>For each year the model was fitted only on earlier years, then compared with the recorded outcome.</p></div>
        <Notice>Not a forecast. DGMS publication dates are unverified, so these results show model fit on past years, not what could have been predicted at the time.</Notice>
        <div className="predict-controls">
          <label>Subsidiary <select value={hcSub} onChange={e=>setHcSub(e.target.value)}>{SUBS.map(s=><option key={s}>{s}</option>)}</select></label>
          <label>Year <select value={hcYear} onChange={e=>setHcYear(e.target.value)}>{HINDCAST_YEARS.map(y=><option key={y}>{y}</option>)}</select></label>
          <button className="btn-predict" onClick={runHindcast}><History size={18}/>Run hindcast</button>
        </div>
        {hindcast && <div className="prediction-results">
          <div className="metric-grid">
            <MetricCard label="Recorded fatal accidents" value={hindcast.observed_fatal_accidents} note={`${hindcast.subsidiary}, ${hindcast.forecast_year}`} color="#b42318"/>
            <MetricCard label="Exposure model" value={fmt(hindcast.model_expected_count,1)} note={`90% range ${hindcast.range_90pct[0]}–${hindcast.range_90pct[1]}`} color="#2e7d4f"/>
            <MetricCard label="3-year average" value={fmt(hindcast.rolling_3yr_mean,1)} note="benchmark"/>
            <MetricCard label="Previous year" value={hindcast.persistence_baseline} note="persistence"/>
          </div>
          <article className="india-card"><span className="eyebrow">EXPLANATION</span><h3>Why this expected count?</h3>
            <p className="explain">{hindcast.explanation.method}: <b>{fmt(hindcast.explanation.implied_rate_per_million_manshifts,3)}</b> fatal accidents per million manshifts × <b>{fmt(hindcast.prior_year_manshifts_million,2)} M</b> manshifts worked in {hindcast.forecast_year - 1} = <b>{fmt(hindcast.model_expected_count,2)}</b>. Fitted on target years {hindcast.trained_on_target_years}.</p>
            <p className="small-note">{hindcast.explanation.interpretation}</p></article>
        </div>}
        <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">ALL HINDCAST YEARS</span><h3>{hcSub}: recorded vs expected</h3></div></div>
          <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><LineChart data={hindcastChart} margin={{top:10,right:14,left:0,bottom:0}}><CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis dataKey="year" tick={AXIS} tickLine={false}/><YAxis allowDecimals={false} tick={AXIS} tickLine={false} axisLine={false}/><Tooltip contentStyle={TIP} formatter={v => fmt(v,1)}/><Legend wrapperStyle={{fontSize:12}}/>
            <Line dataKey="actual" name="Recorded" stroke="#b42318" strokeWidth={2.5} dot={{r:4}}/>
            <Line dataKey={PRIMARY} name="Exposure model" stroke="#2e7d4f" strokeWidth={2} dot={{r:3}}/>
            <Line dataKey="Rolling 3-year mean" name="3-year average" stroke="#1f5f9e" strokeWidth={2} strokeDasharray="5 3" dot={{r:3}}/>
            <Line dataKey="Persistence (prior year)" name="Previous year" stroke="#5f6b7a" strokeWidth={1.5} strokeDasharray="2 3" dot={{r:2}}/>
          </LineChart></ResponsiveContainer></div>
          <p className="small-note">Years without an eligible outcome or prior-year exposure are omitted, not zero.</p></article>
      </section>}

      {tab === 'scenario' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">EXPOSURE SCENARIO</span><h2>Expected fatal accidents at a given amount of work</h2>
          <p>Scales a subsidiary's 2011–2016 fatal-accident rate to the number of manshifts you enter.</p></div>
        <Notice>This shows how expected counts depend on exposure. It does not estimate the effect of any safety measure and is not a forecast.</Notice>
        <div className="whatif-controls">
          <label>Subsidiary <select value={scSub} onChange={e=>setScSub(e.target.value)}>{SUBS.map(s=><option key={s}>{s}</option>)}</select></label>
          <label>Manshifts (million) <input type="number" value={scMs} onChange={e=>setScMs(e.target.value)} min={0.1} max={40} step={0.5}/></label>
          <button className="btn-predict" onClick={runScenario}><Scale size={18}/>Calculate</button>
        </div>
        {scenario && <div className="metric-grid">
          <MetricCard label="Expected fatal accidents" value={fmt(scenario.expected_fatal_accidents,1)} note={`${fmt(scenario.rate_per_million_manshifts,3)} per million × ${scenario.manshifts_million} M`} color="#2e7d4f"/>
          <MetricCard label="Rate uncertainty" value={`${fmt(scenario.rate_uncertainty_range[0],1)}–${fmt(scenario.rate_uncertainty_range[1],1)}`} note="from the 95% interval of the rate"/>
          <MetricCard label="Year-to-year range" value={`${scenario.year_to_year_range_90pct[0]}–${scenario.year_to_year_range_90pct[1]}`} note="90% Poisson range at the expected count"/>
          <MetricCard label="Typical annual manshifts" value={`${fmt(scenario.historical_mean_annual_manshifts_million,1)} M`} note={`${scenario.subsidiary}, 2010–2015`}/>
        </div>}
      </section>}

      {tab === 'company' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">SUBSIDIARY RECORD</span><h2>Eligible outcomes and exposure by year</h2><p>{series?.note}</p></div>
        <article className="india-card chart-card"><div className="card-heading"><div><span className="eyebrow">TREND</span><h3>{company} · fatal accidents and rate</h3></div>
          <select value={company} onChange={e=>setCompany(e.target.value)}>{SUBS.map(x=><option key={x}>{x}</option>)}</select></div>
          <div className="chart-wrap"><ResponsiveContainer width="100%" height="100%"><LineChart data={seriesChart} margin={{top:10,right:14,left:0,bottom:0}}><CartesianGrid strokeDasharray="3 4" stroke="#e2e6eb"/><XAxis dataKey="year" tick={AXIS} tickLine={false}/><YAxis yAxisId="c" allowDecimals={false} tick={AXIS} tickLine={false} axisLine={false}/><YAxis yAxisId="r" orientation="right" tick={AXIS} tickLine={false} axisLine={false}/><Tooltip contentStyle={TIP} formatter={v => fmt(v,2)}/><Legend wrapperStyle={{fontSize:12}}/>
            <Line yAxisId="c" dataKey="fatal_accidents" name="Fatal accidents" stroke="#b42318" strokeWidth={2.5} dot={{r:3}} connectNulls={false}/>
            <Line yAxisId="r" dataKey="rate" name="Per million manshifts" stroke="#2e7d4f" strokeWidth={2} dot={{r:3}} connectNulls={false}/>
          </LineChart></ResponsiveContainer></div></article>
        <article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Year</th><th>Fatal acc.</th><th>Fatalities</th><th>Serious acc.</th><th>Serious inj.</th><th>Manshifts (M)</th><th>Rate</th><th>Basis</th><th>Source</th></tr></thead>
          <tbody>{series?.records?.map(r => <tr key={r.year}><td>{r.year}</td><td><b>{r.fatal_accidents ?? '—'}</b></td><td>{r.fatalities ?? '—'}</td><td>{r.serious_accidents ?? '—'}</td><td>{r.serious_injuries ?? '—'}</td><td>{r.manshifts_total ? fmt(r.manshifts_total/1e6,2) : '—'}</td><td>{fmt(r.fatal_accidents_per_million_manshifts,3)}</td><td>{r.admitted_by === 'amendment_A1' ? 'Amendment A1' : r.admitted_by ? 'v1 rules' : '—'}</td><td className="source-cell">{r.source_document_title ?? '—'}</td></tr>)}</tbody></table></div></article>
      </section>}

      {tab === 'mines' && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">LOK SABHA QUESTION 181</span><h2>Mine-wise accident records</h2><p>Accident-listed mines, 2020–2024 (2024 provisional). A separate descriptive dataset: mines not listed are unknown, not accident-free, and it is not used for modelling.</p></div>
        <div className="filter-row">
          <select value={mineYear} onChange={e=>setMineYear(e.target.value)}><option value="">All years</option>{[2020,2021,2022,2023,2024].map(y=><option key={y}>{y}</option>)}</select>
          <div className="search-control"><Search size={16}/><input value={mineQuery} onChange={e=>setMineQuery(e.target.value)} onKeyDown={e=>e.key==='Enter'&&setMineSearch(mineQuery)} placeholder="Search mine name…"/><button onClick={()=>setMineSearch(mineQuery)}>Search</button></div>
          <span>{mineCount} records</span>
        </div>
        <article className="india-card table-card"><div className="table-scroll"><table><thead><tr><th>Year</th><th>State</th><th>Mine</th><th>Fatal acc.</th><th>Fatalities</th><th>Serious acc.</th><th>Status</th></tr></thead><tbody>{mineRows.map((r,i) => <tr key={i}><td>{r.year}</td><td>{r.state}</td><td>{r.mine_name}</td><td>{r.fatal_accidents}</td><td>{r.fatalities}</td><td>{r.serious_accidents}</td><td>{r.data_status}</td></tr>)}</tbody></table></div></article>
      </section>}

      {tab === 'methods' && modelInfo && <section className="page-content">
        <div className="section-intro"><span className="eyebrow">METHODOLOGY</span><h2>Methods & sources</h2><p>Indian sources only. Every value traces to a source edition, page and checksum in the project data folder.</p></div>
        <div className="content-grid method-grid">
          <article className="india-card"><span className="eyebrow">MODELS</span><h3>Baselines, count models, exposure model</h3><dl>
            <dt>Target</dt><dd>{modelInfo.target}</dd>
            <dt>Exposure</dt><dd>{modelInfo.exposure}</dd>
            <dt>Predictors</dt><dd>{modelInfo.features.join(' · ')}</dd>
            <dt>Count models</dt><dd>{modelInfo.count_evaluation}</dd>
            <dt>Exposure models</dt><dd>{modelInfo.exposure_evaluation}</dd>
            <dt>Dispersion</dt><dd>{modelInfo.dispersion ? `${modelInfo.dispersion.dispersion} (Pearson χ²/df; no overdispersion)` : '—'}</dd>
            <dt>Explanation</dt><dd>{modelInfo.explanation_method}</dd>
          </dl></article>
          <article className="india-card"><span className="eyebrow">WHAT THE EVIDENCE SUPPORTS</span><h3>Conclusions</h3><ul className="plain-list">
            <li>On 2010–2022, a subsidiary's 3–5 year average is the best predictor of next year's fatal accidents.</li>
            <li>Poisson and Gradient Boosting on past counts are no better than repeating last year's count.</li>
            <li>The exposure model leads on 2013–2016 but the lead is not statistically significant (four test years).</li>
            <li>Subsidiaries differ once exposure is taken into account; only MCL is clearly below average.</li>
          </ul></article>
        </div>
        <article className="india-card table-card"><span className="eyebrow">EVALUATION · 2010–2022 · 100 TEST ROWS</span><h3>Count models (rolling origin)</h3>
          <div className="table-scroll"><table><thead><tr><th>Model</th><th>MAE</th><th>RMSE</th><th>Poisson deviance</th><th>Bias</th></tr></thead>
          <tbody>{modelInfo.count_metrics.map(m => <tr key={m.model}><td>{m.model === BENCHMARK ? <b>{m.model}</b> : m.model}</td><td>{fmt(m.mae)}</td><td>{fmt(m.rmse)}</td><td>{fmt(m.poisson_deviance)}</td><td>{fmt(m.bias_mean_predicted_minus_actual)}</td></tr>)}</tbody></table></div></article>
        <article className="india-card table-card"><span className="eyebrow">EVALUATION · 2013–2016 · 31 TEST ROWS</span><h3>Exposure-offset models</h3>
          <div className="table-scroll"><table><thead><tr><th>Model</th><th>MAE</th><th>RMSE</th><th>Poisson deviance</th><th>Bias</th></tr></thead>
          <tbody>{modelInfo.exposure_metrics.map(m => <tr key={m.model}><td>{m.model === PRIMARY ? <b>{m.model}</b> : m.model}</td><td>{fmt(m.mae)}</td><td>{fmt(m.rmse)}</td><td>{fmt(m.poisson_deviance)}</td><td>{fmt(m.bias_mean_predicted_minus_actual)}</td></tr>)}</tbody></table></div>
          <p className="small-note">Lower is better for MAE, RMSE and deviance. Bias = average predicted minus actual. Every model is refitted only on earlier years before each test year.</p></article>
        {overview && <article className="india-card"><span className="eyebrow">LIMITATIONS</span><h3>What the results can and cannot tell you</h3>
          <ul className="plain-list">{overview.limitations.map(l => <li key={l}>{l}</li>)}</ul></article>}
        <article className="india-card"><span className="eyebrow">KEY TERMS</span><h3>Words used in this app</h3>
          <dl className="terms">{KEY_TERMS.map(([t, d]) => <div key={t}><dt>{t}</dt><dd>{d}</dd></div>)}</dl></article>
        <article className="india-card sources-card"><span className="eyebrow">DATA SOURCES</span><h3>Indian source register</h3><ul>
          {sources?.sources?.map(s => <li key={s.name}><b>{s.name}</b> — {s.use}{s.years_used ? ` (${s.years_used})` : ''}{s.editions ? `; editions ${s.editions.map(e => e.reference_year).join(', ')}` : ''}</li>)}
        </ul></article>
      </section>}

      <footer className="india-footer">MineSight · Data sources: DGMS and Ministry of Coal</footer>
    </main>
  </div>;
}

// Shows the sign-in page until the API accepts this tab's token.
export default function App() {
  const [user, setUser] = useState(null);
  const [checking, setChecking] = useState(Boolean(getToken()));

  useEffect(() => {
    const signedOut = () => setUser(null);
    window.addEventListener(SIGNED_OUT_EVENT, signedOut);
    if (getToken()) get('/auth/me').then(d => setUser(d.user)).catch(() => {}).finally(() => setChecking(false));
    return () => window.removeEventListener(SIGNED_OUT_EVENT, signedOut);
  }, []);

  async function signOut() {
    await post('/auth/logout', {}).catch(() => {});
    setToken(null);
    setUser(null);
  }

  if (checking) return <div className="login-page"><p className="small-note login-checking">Checking sign-in…</p></div>;
  return user ? <Dashboard user={user} onSignOut={signOut}/> : <LoginPage onSignedIn={setUser}/>;
}
