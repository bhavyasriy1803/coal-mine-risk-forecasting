import { useState } from 'react';
import { AlertTriangle, Eye, EyeOff, LockKeyhole, UserRound } from 'lucide-react';
import { apiFetch, setToken } from './session.js';

export default function LoginPage({ onSignedIn }) {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [show, setShow] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  async function submit(e) {
    e.preventDefault();
    setBusy(true); setError('');
    try {
      const d = await apiFetch('/api/india/auth/login', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username: username.trim(), password }),
      });
      setToken(d.token);
      onSignedIn(d.user);
    } catch (err) {
      setError(err.message);
      setPassword('');
    } finally {
      setBusy(false);
    }
  }

  return <div className="login-page">
    <main className="login-main">
      <div className="login-panel">
        <section className="login-side">
          <div className="brand-lockup"><div className="brand-mark">M</div><div><b>MineSight</b><small>Coal Mine Safety</small></div></div>
          <div className="login-side-text">
            <h2>Coal Mine Safety Risk Assessment</h2>
            <p>Risk prediction, accident causes and analysis for Coal India subsidiaries.</p>
          </div>
          <small className="login-side-foot">Data: DGMS · Ministry of Coal</small>
        </section>
        <form className="login-form" onSubmit={submit}>
          <h1>Sign in</h1>
          <p className="login-sub">Enter your username and password to continue.</p>
          <label>Username<span className="input-icon"><UserRound size={16}/>
            <input autoFocus autoComplete="username" value={username} onChange={e => setUsername(e.target.value)} required/></span></label>
          <label>Password<span className="input-icon password-field"><LockKeyhole size={16}/>
            <input type={show ? 'text' : 'password'} autoComplete="current-password" value={password} onChange={e => setPassword(e.target.value)} required/>
            <button type="button" onClick={() => setShow(!show)} aria-label={show ? 'Hide password' : 'Show password'}>{show ? <EyeOff size={16}/> : <Eye size={16}/>}</button>
          </span></label>
          {error && <div className="login-error"><AlertTriangle size={14}/>{error}</div>}
          <button className="btn-predict login-submit" disabled={busy}>{busy ? 'Signing in…' : 'Sign in'}</button>
        </form>
      </div>
      <small className="login-copy">© {new Date().getFullYear()} MineSight</small>
    </main>
  </div>;
}
