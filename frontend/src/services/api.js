const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'
let token = localStorage.getItem('evently_token') || ''
export const setToken = value => { token = value || ''; if (token) localStorage.setItem('evently_token', token); else localStorage.removeItem('evently_token') }
export async function api(path, options = {}) {
  const headers = { 'Content-Type': 'application/json', ...(token ? { Authorization: `Bearer ${token}` } : {}), ...options.headers }
  const response = await fetch(`${API_URL}${path}`, { ...options, headers })
  if (response.status === 204) return null
  const data = await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(data.detail || 'Something went wrong. Please try again.')
  return data
}
