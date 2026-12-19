
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../../models/shared/AuthContext'

function Login() {
  const [role, setRole] = useState('employee')
  const [identifier, setIdentifier] = useState('')
  const [accountCode, setAccountCode] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const { login } = useAuth()
  const navigate = useNavigate()

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setLoading(true)

    const credentials = {
      role,
      identifier,
      password,
      ...(role === 'admin'
        ? { admin_id: Number(accountCode) }
        : { employee_code: accountCode }),
    }

    try {
      await login(credentials)

      navigate(
        role === 'admin' ? '/admin/dashboard' : '/employee/dashboard'
      )
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="login-container">
      <form className="login-form" onSubmit={handleSubmit}>
        <h1>Staffin</h1>
        <p>Staff & Leave Management System</p>

        <label>Login as</label>
        <select value={role} onChange={(e) => setRole(e.target.value)}>
          <option value="employee">Employee</option>
          <option value="admin">Admin</option>
        </select>

        <label>Username</label>
        <input
          type="text"
          value={identifier}
          onChange={(e) => setIdentifier(e.target.value)}
          required
        />

        <label>{role === 'admin' ? 'Admin ID' : 'Employee Code'}</label>
        <input
          type="text"
          value={accountCode}
          onChange={(e) => setAccountCode(e.target.value)}
          required
        />

        <label>Password</label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />

        {error && <p className="error-message">{error}</p>}

        <button type="submit" disabled={loading}>
          {loading ? 'Logging in...' : 'Login'}
        </button>
      </form>
    </div>
  )
}

export default Login
