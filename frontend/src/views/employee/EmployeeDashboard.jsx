
import { Link } from 'react-router-dom'
import { useAuth } from '../../models/shared/AuthContext'

function EmployeeDashboard() {
  const { user, logout } = useAuth()

  return (
    <div className="dashboard">
      <h1>Staffin Employee Dashboard</h1>
      <p>Welcome, {user?.identifier}</p>

      <div className="dashboard-content">
        <h2>Employee Portal</h2>
        <p>View your profile and manage your leave applications.</p>

        <Link to="/employee/leaves">
          <button type="button">Leave Management</button>
        </Link>
      </div>

      <button type="button" onClick={logout}>Logout</button>
    </div>
  )
}

export default EmployeeDashboard
