import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { analyticsApi } from '@/services/api'
import { TrendingUp, Clock, Target, CheckCircle2 } from 'lucide-react'

export default function Analytics() {
  const [period, setPeriod] = useState('week')

  const { data: analytics, isLoading } = useQuery({
    queryKey: ['analytics', period],
    queryFn: async () => {
      const response = await analyticsApi.getReport(period)
      return response.data
    },
  })

  if (isLoading) {
    return <div className="text-center py-12">Loading analytics...</div>
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">Analytics</h1>
          <p className="text-gray-500 mt-1">Track your progress and patterns</p>
        </div>
        <select
          value={period}
          onChange={(e) => setPeriod(e.target.value)}
          className="input w-auto"
        >
          <option value="week">Last 7 Days</option>
          <option value="month">Last 30 Days</option>
          <option value="year">Last Year</option>
        </select>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <MetricCard
          title="Tasks Created"
          value={analytics?.tasks.created || 0}
          icon={CheckCircle2}
          color="text-blue-600"
          bgColor="bg-blue-50"
        />
        <MetricCard
          title="Tasks Completed"
          value={analytics?.tasks.completed || 0}
          icon={CheckCircle2}
          color="text-green-600"
          bgColor="bg-green-50"
        />
        <MetricCard
          title="Focus Sessions"
          value={analytics?.pomodoro.completed_sessions || 0}
          icon={Clock}
          color="text-red-600"
          bgColor="bg-red-50"
        />
        <MetricCard
          title="Habit Completions"
          value={analytics?.habits.total_completions || 0}
          icon={Target}
          color="text-purple-600"
          bgColor="bg-purple-50"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
            <CheckCircle2 className="w-5 h-5" />
            Task Statistics
          </h2>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Completion Rate</span>
              <div className="flex items-center gap-2">
                <div className="w-32 h-2 bg-gray-200 rounded-full overflow-hidden">
                  <div 
                    className="h-full bg-green-600"
                    style={{ width: `${analytics?.tasks.completion_rate || 0}%` }}
                  />
                </div>
                <span className="font-semibold">
                  {Math.round(analytics?.tasks.completion_rate || 0)}%
                </span>
              </div>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Avg Duration</span>
              <span className="font-semibold">
                {Math.round(analytics?.tasks.average_duration || 0)} min
              </span>
            </div>
          </div>

          <h3 className="font-medium mt-6 mb-3">Tasks by Category</h3>
          <div className="space-y-2">
            {analytics?.tasks.by_category?.map((cat: any) => (
              <div key={cat.category} className="flex justify-between items-center">
                <span className="text-sm text-gray-600 capitalize">{cat.category}</span>
                <span className="text-sm font-medium">{cat.count}</span>
              </div>
            ))}
          </div>
        </div>

        <div className="card">
          <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
            <Clock className="w-5 h-5" />
            Focus Statistics
          </h2>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Total Focus Time</span>
              <span className="font-semibold text-lg">
                {Math.floor((analytics?.pomodoro.total_focus_time || 0) / 60)}h{' '}
                {(analytics?.pomodoro.total_focus_time || 0) % 60}m
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Avg Focus Quality</span>
              <span className="font-semibold text-lg">
                {analytics?.pomodoro.average_focus_quality?.toFixed(1) || 0}/10
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Total Distractions</span>
              <span className="font-semibold text-lg">
                {analytics?.pomodoro.total_distractions || 0}
              </span>
            </div>
          </div>
        </div>

        <div className="card lg:col-span-2">
          <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
            <Target className="w-5 h-5" />
            Habit Streaks
          </h2>
          <div className="space-y-3">
            {analytics?.habits.longest_streaks?.length > 0 ? (
              analytics.habits.longest_streaks.map((item: any, index: number) => (
                <div key={index} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <span className="font-medium">{item.habit}</span>
                  <div className="flex items-center gap-2">
                    <TrendingUp className="w-4 h-4 text-orange-500" />
                    <span className="font-semibold">{item.streak} days</span>
                  </div>
                </div>
              ))
            ) : (
              <p className="text-gray-500 text-center py-8">
                No habit streaks yet. Start building consistency! 🎯
              </p>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

interface MetricCardProps {
  title: string
  value: number
  icon: React.ElementType
  color: string
  bgColor: string
}

function MetricCard({ title, value, icon: Icon, color, bgColor }: MetricCardProps) {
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
