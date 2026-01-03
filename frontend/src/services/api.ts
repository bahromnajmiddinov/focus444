import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export const api = axios.create({
  baseURL: `${API_URL}/api`,
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json',
  },
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const tasksApi = {
  getAll: () => api.get('/tasks/'),
  getById: (id: number) => api.get(`/tasks/${id}/`),
  create: (data: any) => api.post('/tasks/', data),
  update: (id: number, data: any) => api.patch(`/tasks/${id}/`, data),
  delete: (id: number) => api.delete(`/tasks/${id}/`),
  quickCreate: (data: any) => api.post('/tasks/quick_create/', data),
  complete: (id: number) => api.post(`/tasks/${id}/complete/`),
  abandon: (id: number) => api.post(`/tasks/${id}/abandon/`),
  getToday: () => api.get('/tasks/today/'),
  getOverdue: () => api.get('/tasks/overdue/'),
  getPriority: () => api.get('/tasks/priority/'),
}

export const pomodoroApi = {
  getSessions: () => api.get('/pomodoro/sessions/'),
  createSession: (data: any) => api.post('/pomodoro/sessions/', data),
  endSession: (id: number, data: any) => api.post(`/pomodoro/sessions/${id}/end/`, data),
  addDistraction: (id: number, content: string) => 
    api.post(`/pomodoro/sessions/${id}/add_distraction/`, { content }),
  getActive: () => api.get('/pomodoro/sessions/active/'),
  getStats: () => api.get('/pomodoro/sessions/stats/'),
  getStreak: () => api.get('/pomodoro/sessions/streak/'),
}

export const habitsApi = {
  getAll: () => api.get('/habits/'),
  getById: (id: number) => api.get(`/habits/${id}/`),
  create: (data: any) => api.post('/habits/', data),
  update: (id: number, data: any) => api.patch(`/habits/${id}/`, data),
  delete: (id: number) => api.delete(`/habits/${id}/`),
  complete: (id: number, notes?: string) => 
    api.post(`/habits/${id}/complete/`, { notes }),
  skip: (id: number, notes?: string) => 
    api.post(`/habits/${id}/skip/`, { notes }),
  getToday: () => api.get('/habits/today/'),
  getStats: () => api.get('/habits/stats/'),
}

export const notesApi = {
  getDailyToday: () => api.get('/notes/daily/today/'),
  getDailyByDate: (date: string) => api.get(`/notes/daily/by_date/?date=${date}`),
  updateDaily: (id: number, data: any) => api.patch(`/notes/daily/${id}/`, data),
  getAll: () => api.get('/notes/'),
  create: (data: any) => api.post('/notes/', data),
  update: (id: number, data: any) => api.patch(`/notes/${id}/`, data),
  delete: (id: number) => api.delete(`/notes/${id}/`),
  pin: (id: number) => api.post(`/notes/${id}/pin/`),
  archive: (id: number) => api.post(`/notes/${id}/archive/`),
}

export const analyticsApi = {
  getDashboard: () => api.get('/analytics/dashboard/'),
  getReport: (period: string = 'week') => 
    api.get(`/analytics/report/?period=${period}`),
}

export const usersApi = {
  getMe: () => api.get('/users/me/'),
  updateProfile: (data: any) => api.patch('/users/update_profile/', data),
  updatePreferences: (data: any) => api.patch('/users/update_preferences/', data),
}
