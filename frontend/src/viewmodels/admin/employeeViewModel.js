
import {
  getAllEmployees,
  addEmployee,
  updateEmployee,
  deactivateEmployee,
  reactivateEmployee,
} from '../../services/employeeService'

export async function fetchEmployees(token) {
  return getAllEmployees(token)
}

export async function createEmployee(token, employeeDetails) {
  return addEmployee(token, employeeDetails)
}

export async function editEmployee(token, employeeId, employeeDetails) {
  return updateEmployee(token, employeeId, employeeDetails)
}

export async function deactivateEmployeeAccount(token, employeeId) {
  return deactivateEmployee(token, employeeId)
}

export async function reactivateEmployeeAccount(token, employeeId) {
  return reactivateEmployee(token, employeeId)
}
