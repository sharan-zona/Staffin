
import { useEffect, useState } from 'react'
import { useAuth } from '../../models/shared/AuthContext'
import {
  fetchMyLeaves,
  submitLeaveApplication,
  cancelMyLeave,
} from '../../viewmodels/employee/leaveViewModel'

function EmployeeLeaves() {
  const { token } = useAuth()

  const [leaves, setLeaves] = useState([])
  const [startDate, setStartDate] = useState('')
  const [endDate, setEndDate] = useState('')
  const [reason, setReason] = useState('')
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function loadLeaves() {
    try {
      const data = await fetchMyLeaves(token)
      setLeaves(Array.isArray(data) ? data : data.leaves || [])
    } catch (err) {
      setError(err.message)
    }
  }

  useEffect(() => {
    if (token) loadLeaves()
  }, [token])

  async function handleApply(event) {
    event.preventDefault()
    setMessage('')
    setError('')
    setLoading(true)

    try {
      await submitLeaveApplication(token, {
        start_date: startDate,
        end_date: endDate,
        reason,
      })

      setMessage('Leave application submitted successfully.')
      setStartDate('')
      setEndDate('')
      setReason('')
      await loadLeaves()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  async function handleCancel(leaveId) {
    setMessage('')
    setError('')

    try {
      await cancelMyLeave(token, leaveId)
      setMessage('Leave application cancelled.')
      await loadLeaves()
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div className="dashboard">
      <h1>My Leave Management</h1>

      <div className="dashboard-content">
        <h2>Apply for Leave</h2>

        <form onSubmit={handleApply} className="leave-form">
          <label>Start Date</label>
          <input
            type="date"
            value={startDate}
            onChange={(e) => setStartDate(e.target.value)}
            required
          />

          <label>End Date</label>
          <input
            type="date"
            value={endDate}
            min={startDate || undefined}
            onChange={(e) => setEndDate(e.target.value)}
            required
          />

          <label>Reason</label>
          <textarea
            value={reason}
            onChange={(e) => setReason(e.target.value)}
            required
          />

          <button type="submit" disabled={loading}>
            {loading ? 'Submitting...' : 'Apply for Leave'}
          </button>
        </form>
      </div>

      {message && <p className="success-message">{message}</p>}
      {error && <p className="error-message">{error}</p>}

      <div className="dashboard-content">
        <h2>My Leave History</h2>

        {leaves.length === 0 ? (
          <p>No leave applications found.</p>
        ) : (
          leaves.map((leave) => (
            <div className="leave-card" key={leave.leave_id}>
              <p><strong>Leave ID:</strong> {leave.leave_id}</p>
              <p><strong>Start:</strong> {leave.start_date}</p>
              <p><strong>End:</strong> {leave.end_date}</p>
              <p><strong>Days:</strong> {leave.calculated_days}</p>
              <p><strong>Reason:</strong> {leave.reason}</p>
              <p><strong>Status:</strong> {leave.status}</p>

              {leave.status === 'pending' && (
                <button
                  type="button"
                  onClick={() => handleCancel(leave.leave_id)}
                >
                  Cancel Leave
                </button>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default EmployeeLeaves
