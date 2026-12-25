import axios from 'axios'

const request = axios.create({
  baseURL: 'http://127.0.0.1:8000',
  timeout: 10000
})

export function getTodos(params = {}) {
  return request.get('/api/todos/search', { params })
}

export function createTodo(data) {
  return request.post('/api/todos', data)
}

export function updateTodo(id, data) {
  return request.put(`/api/todos/${id}`, data)
}

export function deleteTodo(id) {
  return request.delete(`/api/todos/${id}`)
}

export function toggleTodo(id) {
  return request.patch(`/api/todos/${id}/toggle`)
}
