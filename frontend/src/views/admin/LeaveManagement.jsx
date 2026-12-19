
import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { useAuth } from '../../models/shared/AuthContext'
import {
  fetchAllLeaves,
  updateLeaveReview,
} from '../../viewmodels/admin/leaveViewModel'

function LeaveManagement() {
  const { token } = useAuth()

  const [leaves, setLeaves] = useState([])
  const [comments, setComments] = useState({})
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function loadLeaves() {
    try {
      setLoading(true)
      setError('')

      const data = await fetchAllLeaves(token)
      setLeaves(data.leave_applications || [])
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    if (token) {
      loadLeaves()
    }
  }, [token])

  async function handleReview(leaveId, status) {
    try {
      setMessage('')
      setError('')

      const data = await updateLeaveReview(
        token,
        leaveId,
        status,
        comments[leaveId] || ''
      )

      setMessage(data.message)
      await loadLeaves()
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div className="dashboard">
      <h1>Admin Leave Management</h1>

      <Link to="/admin/dashboard">
        Back to Dashboard
      </Link>

      {message && <p className="success-message">{message}</p>}
      {error && <p className="error-message">{error}</p>}

      {loading && <p>Loading leave applications...</p>}

      {!loading && leaves.length === 0 && (
        <p>No leave applications found.</p>
      )}

      {leaves.map((leave) => (
        <div className="leave-card" key={leave.leave_id}>
          <h2>{leave.employee_name}</h2>

          <p>Employee Code: {leave.employee_code}</p>
          <p>Department: {leave.department}</p>
          <p>Designation: {leave.designation}</p>

          <hr />

          <p>Leave ID: {leave.leave_id}</p>
          <p>Start Date: {leave.start_date}</p>
          <p>End Date: {leave.end_date}</p>
          <p>Total Days: {leave.calculated_days}</p>
          <p>Reason: {leave.reason}</p>
          <p>Status: {leave.status}</p>

          {leave.status === 'pending' && (
            <>
              <label>Admin Comment</label>

              <textarea
                value={comments[leave.leave_id] || ''}
                onChange={(event) =>
                  setComments((previous) => ({
                    ...previous,
                    [leave.leave_id]: event.target.value,
                  }))
                }
                placeholder="Enter an optional comment"
              />

              <div>
                <button
                  type="button"
                  onClick={() =>
                    handleReview(leave.leave_id, 'approved')
                  }
                >
                  Approve
                </button>

                <button
                  type="button"
                  onClick={() =>
                    handleReview(leave.leave_id, 'rejected')
                  }
                >
                  Reject
                </button>
              </div>
            </>
          )}

          {leave.admin_comment && (
            <p>Admin Comment: {leave.admin_comment}</p>
          )}
        </div>
      ))}
    </div>
  )
}

export default LeaveManagement
