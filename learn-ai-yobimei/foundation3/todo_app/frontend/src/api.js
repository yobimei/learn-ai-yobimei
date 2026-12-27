import axios from 'axios'

axios.defaults.baseURL = 'http://127.0.0.1:8000'

export const toggleTodo = (id, isCompleted) => {
  const url = isCompleted
    ? `/api/todos/${id}/pending`
    : `/api/todos/${id}/complete`
  return axios.patch(url)
}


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

