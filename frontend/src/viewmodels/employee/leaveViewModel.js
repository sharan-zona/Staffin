
import {
  applyForLeave,
  getMyLeaves,
  cancelLeave,
} from '../../services/leaveService'

export async function fetchMyLeaves(token) {
  return getMyLeaves(token)
}

export async function submitLeaveApplication(token, leaveDetails) {
  return applyForLeave(token, leaveDetails)
}

export async function cancelMyLeave(token, leaveId) {
  return cancelLeave(token, leaveId)
}
