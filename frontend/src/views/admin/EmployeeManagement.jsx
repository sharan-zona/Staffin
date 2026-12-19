
import { useEffect, useState } from 'react'
import { useAuth } from '../../models/shared/AuthContext'
import {
  fetchEmployees,
  createEmployee,
  editEmployee,
  deactivateEmployeeAccount,
  reactivateEmployeeAccount,
} from '../../viewmodels/admin/employeeViewModel'

function EmployeeManagement() {
  const { token } = useAuth()

  const [employees, setEmployees] = useState([])
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const [editingId, setEditingId] = useState(null)

  const emptyForm = {
    employee_name: '',
    email: '',
    username: '',
    password: '',
    department: '',
    designation: '',
  }

  const [form, setForm] = useState(emptyForm)

  async function loadEmployees() {
    try {
      const data = await fetchEmployees(token)
      setEmployees(data.employees || [])
    } catch (err) {
      setError(err.message)
    }
  }

  useEffect(() => {
    if (token) loadEmployees()
  }, [token])

  function handleChange(event) {
    setForm({
      ...form,
      [event.target.name]: event.target.value,
    })
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setMessage('')
    setError('')
    setLoading(true)

    try {
      if (editingId) {
        const { password, ...employeeDetails } = form
        await editEmployee(token, editingId, employeeDetails)
        setMessage('Employee updated successfully.')
      } else {
        await createEmployee(token, form)
        setMessage('Employee created successfully.')
      }

      setForm(emptyForm)
      setEditingId(null)
      await loadEmployees()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  function handleEdit(employee) {
    setEditingId(employee.employee_id)
    setForm({
      employee_name: employee.employee_name || '',
      email: employee.email || '',
      username: employee.username || '',
      password: '',
      department: employee.department || '',
      designation: employee.designation || '',
    })
    setMessage('')
    setError('')
  }

  async function handleDeactivate(employeeId) {
    if (!window.confirm('Are you sure you want to deactivate this employee?')) {
      return
    }

    try {
      await deactivateEmployeeAccount(token, employeeId)
      setMessage('Employee deactivated successfully.')
      await loadEmployees()
    } catch (err) {
      setError(err.message)
    }
  }

  async function handleReactivate(employeeId) {
    try {
      await reactivateEmployeeAccount(token, employeeId)
      setMessage('Employee reactivated successfully.')
      await loadEmployees()
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div className="dashboard">
      <h1>Employee Management</h1>

      <div className="dashboard-content">
        <h2>{editingId ? 'Edit Employee' : 'Add New Employee'}</h2>

        <form onSubmit={handleSubmit} className="leave-form">
          <label>Employee Name</label>
          <input
            name="employee_name"
            value={form.employee_name}
            onChange={handleChange}
            required
          />

          <label>Email</label>
          <input
            type="email"
            name="email"
            value={form.email}
            onChange={handleChange}
            required
          />

          <label>Username</label>
          <input
            name="username"
            value={form.username}
            onChange={handleChange}
            required
          />

          {!editingId && (
            <>
              <label>Initial Password</label>
              <input
                type="password"
                name="password"
                value={form.password}
                onChange={handleChange}
                minLength={8}
                required
              />
            </>
          )}

          <label>Department</label>
          <input
            name="department"
            value={form.department}
            onChange={handleChange}
            required
          />

          <label>Designation</label>
          <input
            name="designation"
            value={form.designation}
            onChange={handleChange}
            required
          />

          <button type="submit" disabled={loading}>
            {loading
              ? 'Saving...'
              : editingId
                ? 'Update Employee'
                : 'Add Employee'}
          </button>

          {editingId && (
            <button
              type="button"
              onClick={() => {
                setEditingId(null)
                setForm(emptyForm)
              }}
            >
              Cancel Edit
            </button>
          )}
        </form>
      </div>

      {message && <p className="success-message">{message}</p>}
      {error && <p className="error-message">{error}</p>}

      <div className="dashboard-content">
        <h2>Employee List</h2>

        {employees.length === 0 ? (
          <p>No active employees found.</p>
        ) : (
          employees.map((employee) => (
            <div className="leave-card" key={employee.employee_id}>
              <p><strong>ID:</strong> {employee.employee_id}</p>
              <p><strong>Name:</strong> {employee.employee_name}</p>
              <p><strong>Email:</strong> {employee.email}</p>
              <p><strong>Username:</strong> {employee.username}</p>
              <p><strong>Department:</strong> {employee.department}</p>
              <p><strong>Designation:</strong> {employee.designation}</p>

              <button
                type="button"
                onClick={() => handleEdit(employee)}
              >
                Edit
              </button>

              <button
                type="button"
                onClick={() => handleDeactivate(employee.employee_id)}
              >
                Deactivate
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default EmployeeManagement
