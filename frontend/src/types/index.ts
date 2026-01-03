export interface User {
  id: number
  username: string
  email: string
  first_name: string
  last_name: string
  timezone: string
  pomodoro_work_duration: number
  pomodoro_short_break: number
  pomodoro_long_break: number
  pomodoro_sessions_until_long_break: number
  theme: string
  enable_sounds: boolean
  enable_notifications: boolean
  energy_peak_time: string
  created_at: string
}

export interface Task {
  id: number
  title: string
  description: string
  category: 'personal' | 'work' | 'health' | 'learning' | 'creative' | 'administrative'
  priority: 'critical' | 'high' | 'medium' | 'low' | 'someday'
  status: 'not_started' | 'in_progress' | 'blocked' | 'completed' | 'abandoned'
  estimated_duration?: number
  actual_duration?: number
  energy_level?: 'low' | 'medium' | 'high'
  due_date?: string
  reminder_time?: string
  tags: string
  is_recurring: boolean
  recurrence_pattern: string
  parent?: number
  order: number
  is_overdue: boolean
  subtasks_count: number
  completed_at?: string
  created_at: string
  updated_at: string
}

export interface PomodoroSession {
  id: number
  task?: number
  task_title?: string
  session_type: 'work' | 'short_break' | 'long_break'
  planned_duration: number
  actual_duration?: number
  is_completed: boolean
  stop_reason?: string
  focus_quality?: number
  distraction_count: number
  notes: string
  started_at: string
  ended_at?: string
}

export interface Distraction {
  id: number
  content: string
  created_at: string
}

export interface Habit {
  id: number
  name: string
  description: string
  category: string
  icon: string
  color: string
  frequency: 'daily' | 'weekly' | 'monthly' | 'custom'
  target_days: string
  target_count: number
  reminder_time?: string
  reminder_enabled: boolean
  is_active: boolean
  streak: HabitStreak
  completed_today: boolean
  created_at: string
  updated_at: string
}

export interface HabitStreak {
  current_streak: number
  longest_streak: number
  freeze_days_available: number
  freeze_days_used: number
  last_completed_date?: string
  total_completions: number
  success_rate: number
}

export interface DailyNote {
  id: number
  date: string
  morning_intention: string
  evening_reflection: string
  gratitude: string
  wins: string
  challenges: string
  tomorrow_focus: string
  free_form: string
  mood: string
  energy_level?: number
  created_at: string
  updated_at: string
}

export interface Note {
  id: number
  title: string
  content: string
  tags: string
  is_pinned: boolean
  is_archived: boolean
  created_at: string
  updated_at: string
}

export interface DashboardStats {
  today: {
    tasks_completed: number
    tasks_total: number
    pomodoros_completed: number
    habits_completed: number
    habits_total: number
  }
  week: {
    tasks_completed: number
    focus_time_minutes: number
    pomodoros_completed: number
    pomodoros_total: number
  }
  habits: {
    active_streaks: number
    total_habits: number
  }
  alerts: {
    overdue_tasks: number
  }
  priority_tasks: Task[]
}
