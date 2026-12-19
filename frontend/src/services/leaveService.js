
import { apiRequest } from './api'

export function applyForLeave(token, leaveDetails) {
  return apiRequest('/leaves/', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(leaveDetails),
  })
}

export function getMyLeaves(token) {
  return apiRequest('/leaves/my-leaves', {
    method: 'GET',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
}

export function cancelLeave(token, leaveId) {
  return apiRequest(`/leaves/${leaveId}/cancel`, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
}
