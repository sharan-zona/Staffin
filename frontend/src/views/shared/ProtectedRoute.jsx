
import { Navigate, Outlet } from 'react-router-dom'
import { useAuth } from '../../models/shared/AuthContext'

function ProtectedRoute({ allowedRole }) {
  const { user } = useAuth()

  if (!user) {
    return <Navigate to="/" replace />
  }

  if (user.role !== allowedRole) {
    return <Navigate to="/" replace />
  }

  return <Outlet />
}

export default ProtectedRoute
