
import { apiRequest } from './api'

export function getAllLeaves(token) {
  return apiRequest('/leaves/', {
    method: 'GET',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
}

export function reviewLeave(token, leaveId, status, adminComment) {
  return apiRequest(`/leaves/${leaveId}/review`, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({
      status,
      admin_comment: adminComment,
    }),
  })
}
