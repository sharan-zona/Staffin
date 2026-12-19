
import { Link } from 'react-router-dom'
import { useAuth } from '../../models/shared/AuthContext'

function AdminDashboard() {
  const { user, logout } = useAuth()

  return (
    <div className="dashboard">
      <h1>Staffin Admin Dashboard</h1>
      <p>Welcome, {user?.identifier}</p>

      <div className="dashboard-content">
        <h2>Admin Portal</h2>
        <p>Manage employees and oversee staff activities.</p>

        <Link to="/admin/employees">
          <button type="button">Employee Management</button>
        </Link>
        <Link to="/admin/leaves">
  <button type="button">Leave Management</button>
</Link>
      </div>

      <button type="button" onClick={logout}>
        Logout
      </button>
    </div>
  )
}

export default AdminDashboard
