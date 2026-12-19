
import { useAuth } from '../../models/shared/AuthContext'

function AdminDashboard() {
  const { user, logout } = useAuth()

  return (
    <div className="dashboard">
      <h1>Staffin Admin Dashboard</h1>
      <p>Welcome, {user?.identifier}</p>

      <div className="dashboard-content">
        <h2>Administration</h2>
        <p>Manage employees and leave applications.</p>
      </div>

      <button onClick={logout}>Logout</button>
    </div>
  )
}

export default AdminDashboard

