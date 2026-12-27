import { useState } from 'react';
import { Shield, Eye, EyeOff } from 'lucide-react';

const inputStyle = {
  width: '100%', padding: '11px 14px', fontSize: 14,
  border: '1px solid #d1d5db', borderRadius: 8, outline: 'none',
  boxSizing: 'border-box', transition: 'border-color 0.2s, box-shadow 0.2s',
  background: '#f9fafb',
};

export default function Login({ onLogin }) {
  const [mode, setMode] = useState('login');
  const [username, setUsername] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [fullName, setFullName] = useState('');
  const [showPw, setShowPw] = useState(false);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const clearForm = () => { setUsername(''); setEmail(''); setPassword(''); setFullName(''); setError(''); };
  const toggleMode = () => { setMode(m => m === 'login' ? 'register' : 'login'); clearForm(); };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    if (mode === 'register') {
      if (!username.trim()) return setError('Username is required.');
      if (!email.trim() || !email.includes('@')) return setError('Valid email is required.');
      if (password.length < 4) return setError('Password must be at least 4 characters.');
    } else {
      if (!username.trim()) return setError('Enter your username or email.');
      if (!password.trim()) return setError('Enter your password.');
    }

    setLoading(true);
    try {
      const endpoint = mode === 'register' ? '/api/auth/register' : '/api/auth/login';
      const body = mode === 'register'
        ? { username: username.trim(), email: email.trim(), password, full_name: fullName.trim() }
        : { username: username.trim(), password };

      const res = await fetch(`http://localhost:8000${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      });
      const data = await res.json();
      if (!res.ok) {
        setError(data.detail || 'Something went wrong.');
        return;
      }
      onLogin(data.token, data.username);
    } catch {
      setError('Cannot reach the server. Make sure the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleFocus = (e) => { e.target.style.borderColor = '#2563eb'; e.target.style.boxShadow = '0 0 0 3px rgba(37,99,235,0.08)'; };
  const handleBlur = (e) => { e.target.style.borderColor = '#d1d5db'; e.target.style.boxShadow = 'none'; };

  return (
    <div style={{
      minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center',
      background: 'linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%)',
    }}>
      <div style={{
        width: 420, background: '#fff', borderRadius: 16, padding: '44px 40px',
        boxShadow: '0 25px 50px rgba(0,0,0,0.25)',
      }}>
        {/* Logo */}
        <div style={{ textAlign: 'center', marginBottom: 28 }}>
          <div style={{
            width: 56, height: 56, borderRadius: 14,
            background: 'linear-gradient(135deg, #2563eb, #1d4ed8)',
            display: 'inline-flex', alignItems: 'center', justifyContent: 'center', marginBottom: 14,
          }}>
            <Shield size={28} color="#fff" />
          </div>
          <h1 style={{ fontSize: 22, fontWeight: 700, color: '#0f172a', margin: 0 }}>MineSight</h1>
          <p style={{ fontSize: 13, color: '#64748b', marginTop: 4 }}>
            {mode === 'login' ? 'Sign in to your account' : 'Create a new account'}
          </p>
        </div>

        <form onSubmit={handleSubmit}>
          {mode === 'register' && (
            <div style={{ marginBottom: 16 }}>
              <label style={{ fontSize: 13, fontWeight: 500, color: '#374151', display: 'block', marginBottom: 6 }}>Full Name</label>
              <input type="text" value={fullName} onChange={e => { setFullName(e.target.value); setError(''); }}
                placeholder="Enter your full name" autoComplete="name" style={inputStyle}
                onFocus={handleFocus} onBlur={handleBlur} />
            </div>
          )}

          <div style={{ marginBottom: 16 }}>
            <label style={{ fontSize: 13, fontWeight: 500, color: '#374151', display: 'block', marginBottom: 6 }}>
              {mode === 'register' ? 'Username' : 'Username or Email'}
            </label>
            <input type="text" value={username} onChange={e => { setUsername(e.target.value); setError(''); }}
              placeholder={mode === 'register' ? 'Choose a username' : 'Enter username or email'}
              autoComplete="username" style={inputStyle}
              onFocus={handleFocus} onBlur={handleBlur} />
          </div>

          {mode === 'register' && (
            <div style={{ marginBottom: 16 }}>
              <label style={{ fontSize: 13, fontWeight: 500, color: '#374151', display: 'block', marginBottom: 6 }}>Email</label>
              <input type="email" value={email} onChange={e => { setEmail(e.target.value); setError(''); }}
                placeholder="you@example.com" autoComplete="email" style={inputStyle}
                onFocus={handleFocus} onBlur={handleBlur} />
            </div>
          )}

          <div style={{ marginBottom: 16 }}>
            <label style={{ fontSize: 13, fontWeight: 500, color: '#374151', display: 'block', marginBottom: 6 }}>Password</label>
            <div style={{ position: 'relative' }}>
              <input type={showPw ? 'text' : 'password'} value={password}
                onChange={e => { setPassword(e.target.value); setError(''); }}
                placeholder={mode === 'register' ? 'Create a password (min 4 chars)' : 'Enter password'}
                autoComplete={mode === 'register' ? 'new-password' : 'current-password'}
                style={{ ...inputStyle, paddingRight: 44 }}
                onFocus={handleFocus} onBlur={handleBlur} />
              <button type="button" tabIndex={-1} onMouseDown={e => e.preventDefault()}
                onClick={() => setShowPw(v => !v)} style={{
                  position: 'absolute', right: 10, top: '50%', transform: 'translateY(-50%)',
                  background: 'none', border: 'none', cursor: 'pointer', color: '#94a3b8', padding: 4,
                }}>
                {showPw ? <EyeOff size={18} /> : <Eye size={18} />}
              </button>
            </div>
          </div>

          {error && (
            <div style={{
              padding: '10px 14px', marginBottom: 16, fontSize: 13, color: '#b91c1c',
              background: '#fef2f2', borderRadius: 8, border: '1px solid #fecaca',
            }}>
              {error}
            </div>
          )}

          <button type="submit" disabled={loading} style={{
            width: '100%', padding: '11px 0', fontSize: 14, fontWeight: 600, color: '#fff',
            background: loading ? '#93c5fd' : 'linear-gradient(135deg, #2563eb, #1d4ed8)',
            border: 'none', borderRadius: 8, cursor: loading ? 'wait' : 'pointer',
            transition: 'opacity 0.2s', marginBottom: 16,
          }}>
            {loading
              ? (mode === 'register' ? 'Creating account...' : 'Signing in...')
              : (mode === 'register' ? 'Create Account' : 'Sign In')}
          </button>
        </form>

        <div style={{ textAlign: 'center', fontSize: 13, color: '#64748b' }}>
          {mode === 'login' ? (
            <>Don't have an account?{' '}
              <button onClick={toggleMode} style={{
                background: 'none', border: 'none', color: '#2563eb', fontWeight: 600,
                cursor: 'pointer', fontSize: 13, textDecoration: 'underline',
              }}>Create Account</button>
            </>
          ) : (
            <>Already registered?{' '}
              <button onClick={toggleMode} style={{
                background: 'none', border: 'none', color: '#2563eb', fontWeight: 600,
                cursor: 'pointer', fontSize: 13, textDecoration: 'underline',
              }}>Sign In</button>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
