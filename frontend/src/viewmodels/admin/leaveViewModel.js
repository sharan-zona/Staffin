
import {
  getAllLeaves,
  reviewLeave,
} from '../../services/adminLeaveService'

export async function fetchAllLeaves(token) {
  return getAllLeaves(token)
}

export async function updateLeaveReview(
  token,
  leaveId,
  status,
  adminComment
) {
  return reviewLeave(token, leaveId, status, adminComment)
}

