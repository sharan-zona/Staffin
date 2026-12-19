
import { apiRequest } from './api'

export function getAllEmployees(token) {
  return apiRequest('/employees/', {
    method: 'GET',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
}

export function addEmployee(token, employeeDetails) {
  return apiRequest('/employees/', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(employeeDetails),
  })
}

export function updateEmployee(token, employeeId, employeeDetails) {
  return apiRequest(`/employees/${employeeId}`, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(employeeDetails),
  })
}

export function deactivateEmployee(token, employeeId) {
  return apiRequest(`/employees/${employeeId}`, {
    method: 'DELETE',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
}

export function reactivateEmployee(token, employeeId) {
  return apiRequest(`/employees/${employeeId}/reactivate`, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
}
