import './App.css'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import LeaveManagement from './views/admin/LeaveManagement'
import { AuthProvider } from './models/shared/AuthContext'
import EmployeeManagement from './views/admin/EmployeeManagement'
import Login from './views/shared/Login'
import ProtectedRoute from './views/shared/ProtectedRoute'
import AdminDashboard from './views/admin/AdminDashboard'
import EmployeeDashboard from './views/employee/EmployeeDashboard'
import EmployeeLeaves from './views/employee/EmployeeLeaves'

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Login />} />
<Route element={<ProtectedRoute allowedRole="admin" />}>
  <Route
    path="/admin/dashboard"
    element={<AdminDashboard />}
  />
  <Route
    path="/admin/employees"
    element={<EmployeeManagement />}
  />
  <Route path="/admin/leaves" element={<LeaveManagement />} />
</Route>

         <Route element={<ProtectedRoute allowedRole="employee" />}>
  <Route
    path="/employee/dashboard"
    element={<EmployeeDashboard />}
  />
  <Route
    path="/employee/leaves"
    element={<EmployeeLeaves />}
  />
</Route>

          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  )
}

export default App
