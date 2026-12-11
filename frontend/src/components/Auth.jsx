import { useState } from 'react'
import { Ticket } from 'lucide-react'

export default function Auth({ onAuth }) {
  const [mode, setMode] = useState('login')
  const [form, setForm] = useState({ name: '', email: '', password: '' })
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  async function submit(e) {
    e.preventDefault(); setError(''); setBusy(true)
    try { await onAuth(mode, form) } catch (err) { setError(err.message) } finally { setBusy(false) }
  }
  return <main className="auth-wrap"><section className="auth-card"><div className="brand-mark"><Ticket size={22}/></div><p className="eyebrow">YOUR NEXT GREAT EXPERIENCE</p><h1>{mode === 'login' ? 'Welcome back.' : 'Find your people.'}</h1><p className="muted">{mode === 'login' ? 'Sign in to discover and book unforgettable events.' : 'Create an account and make room for something memorable.'}</p><form onSubmit={submit} className="form-stack">{mode === 'register' && <label>Full name<input required minLength="2" value={form.name} onChange={e=>setForm({...form,name:e.target.value})} placeholder="Your name"/></label>}<label>Email address<input required type="email" value={form.email} onChange={e=>setForm({...form,email:e.target.value})} placeholder="you@example.com"/></label><label>Password<input required minLength="8" type="password" value={form.password} onChange={e=>setForm({...form,password:e.target.value})} placeholder="At least 8 characters"/></label>{error && <p className="error">{error}</p>}<button className="primary-btn" disabled={busy}>{busy ? 'Please wait…' : mode === 'login' ? 'Sign in' : 'Create account'}</button></form><p className="switch-auth">{mode === 'login' ? 'New to Evently?' : 'Already have an account?'} <button onClick={()=>{setMode(mode==='login'?'register':'login');setError('')}}>{mode==='login'?'Create account':'Sign in'}</button></p></section></main>
}
