import { useQuery } from '@tanstack/react-query'
import { analyticsApi } from '@/services/api'
import { CheckCircle2, Timer, Target, AlertCircle, TrendingUp } from 'lucide-react'
import type { DashboardStats } from '@/types'

export default function Dashboard() {
  const { data: stats, isLoading } = useQuery<DashboardStats>({
    queryKey: ['dashboard-stats'],
    queryFn: async () => {
      const response = await analyticsApi.getDashboard()
      return response.data
    },
    refetchInterval: 30000,
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    )
  }

  return (
    <div className="space-y-8 animate-fade-in">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">
          Welcome back! 👋
        </h1>
        <p className="text-gray-500 mt-2">
          Here's what's happening today
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard
          title="Tasks Today"
          value={`${stats?.today.tasks_completed || 0}/${stats?.today.tasks_total || 0}`}
          icon={CheckCircle2}
          color="text-green-600"
          bgColor="bg-green-50"
        />
        <StatCard
          title="Pomodoros"
          value={stats?.today.pomodoros_completed || 0}
          icon={Timer}
          color="text-red-600"
          bgColor="bg-red-50"
        />
        <StatCard
          title="Habits"
          value={`${stats?.today.habits_completed || 0}/${stats?.today.habits_total || 0}`}
          icon={Target}
          color="text-purple-600"
          bgColor="bg-purple-50"
        />
        <StatCard
          title="Active Streaks"
          value={stats?.habits.active_streaks || 0}
          icon={TrendingUp}
          color="text-blue-600"
          bgColor="bg-blue-50"
        />
      </div>

      {stats && stats.alerts.overdue_tasks > 0 && (
        <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 flex items-start gap-3">
          <AlertCircle className="w-5 h-5 text-yellow-600 mt-0.5" />
          <div>
            <h3 className="font-medium text-yellow-900">
              You have {stats.alerts.overdue_tasks} overdue task{stats.alerts.overdue_tasks > 1 ? 's' : ''}
            </h3>
            <p className="text-sm text-yellow-700 mt-1">
              Don't worry! Let's tackle them one at a time. 💪
            </p>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <h2 className="text-xl font-semibold mb-4">This Week</h2>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Tasks Completed</span>
              <span className="font-semibold text-lg">
                {stats?.week.tasks_completed || 0}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Focus Time</span>
              <span className="font-semibold text-lg">
                {Math.floor((stats?.week.focus_time_minutes || 0) / 60)}h {(stats?.week.focus_time_minutes || 0) % 60}m
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Pomodoro Success Rate</span>
              <span className="font-semibold text-lg">
                {stats?.week.pomodoros_total 
                  ? Math.round((stats.week.pomodoros_completed / stats.week.pomodoros_total) * 100)
                  : 0}%
              </span>
            </div>
          </div>
        </div>

        <div className="card">
          <h2 className="text-xl font-semibold mb-4">Priority Tasks</h2>
          {stats?.priority_tasks && stats.priority_tasks.length > 0 ? (
            <div className="space-y-3">
              {stats.priority_tasks.slice(0, 5).map((task) => (
                <div
                  key={task.id}
                  className="flex items-start gap-3 p-3 bg-gray-50 rounded-lg"
                >
                  <div className={`w-2 h-2 rounded-full mt-2 ${
                    task.priority === 'critical' ? 'bg-red-600' :
                    task.priority === 'high' ? 'bg-orange-500' :
                    'bg-yellow-500'
                  }`} />
                  <div className="flex-1 min-w-0">
                    <p className="font-medium text-gray-900 truncate">
                      {task.title}
                    </p>
                    <p className="text-sm text-gray-500">
                      {task.category}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500 text-center py-8">
              No priority tasks. Great job! 🎉
            </p>
          )}
        </div>
      </div>
    </div>
  )
}

interface StatCardProps {
  title: string
  value: string | number
  icon: React.ElementType
  color: string
  bgColor: string
}

function StatCard({ title, value, icon: Icon, color, bgColor }: StatCardProps) {
  return (
    <div className="card">
      <div className="flex items-start justify-between">
        <div>
          <p className="text-sm text-gray-600 mb-1">{title}</p>
          <p className="text-3xl font-bold">{value}</p>
        </div>
        <div className={`${bgColor} ${color} p-3 rounded-lg`}>
          <Icon className="w-6 h-6" />
        </div>
      </div>
    </div>
  )
}
