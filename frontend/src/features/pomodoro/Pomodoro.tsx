import { useState, useEffect } from 'react'
import { useMutation, useQueryClient, useQuery } from '@tanstack/react-query'
import { pomodoroApi } from '@/services/api'
import { Play, Pause, RotateCcw, Coffee } from 'lucide-react'
import toast from 'react-hot-toast'

export default function Pomodoro() {
  const [isActive, setIsActive] = useState(false)
  const [isPaused, setIsPaused] = useState(false)
  const [timeLeft, setTimeLeft] = useState(25 * 60)
  const [duration] = useState(25)
  const [sessionId, setSessionId] = useState<number | null>(null)
  const queryClient = useQueryClient()

  const { data: stats } = useQuery({
    queryKey: ['pomodoro-stats'],
    queryFn: async () => {
      const response = await pomodoroApi.getStats()
      return response.data
    },
  })

  const startMutation = useMutation({
    mutationFn: () => pomodoroApi.createSession({
      session_type: 'work',
      planned_duration: duration,
    }),
    onSuccess: (response) => {
      setSessionId(response.data.id)
      setIsActive(true)
      setIsPaused(false)
      toast.success('Pomodoro started! Focus time! 🍅')
    },
  })

  const endMutation = useMutation({
    mutationFn: (id: number) => pomodoroApi.endSession(id, {
      is_completed: timeLeft === 0,
      focus_quality: 8,
    }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['pomodoro-stats'] })
      setIsActive(false)
      setSessionId(null)
      setTimeLeft(duration * 60)
      toast.success('Session complete! Take a break! ☕')
    },
  })

  useEffect(() => {
    let interval: NodeJS.Timeout | null = null

    if (isActive && !isPaused && timeLeft > 0) {
      interval = setInterval(() => {
        setTimeLeft((time) => {
          if (time <= 1 && sessionId) {
            endMutation.mutate(sessionId)
            return 0
          }
          return time - 1
        })
      }, 1000)
    }

    return () => {
      if (interval) clearInterval(interval)
    }
  }, [isActive, isPaused, timeLeft, sessionId])

  const handleStart = () => {
    if (!sessionId) {
      startMutation.mutate()
    } else {
      setIsPaused(false)
    }
  }

  const handlePause = () => {
    setIsPaused(true)
  }

  const handleReset = () => {
    if (sessionId) {
      endMutation.mutate(sessionId)
    } else {
      setTimeLeft(duration * 60)
      setIsActive(false)
      setIsPaused(false)
    }
  }

  const minutes = Math.floor(timeLeft / 60)
  const seconds = timeLeft % 60
  const progress = ((duration * 60 - timeLeft) / (duration * 60)) * 100

  return (
    <div className="max-w-2xl mx-auto space-y-8">
      <div className="text-center">
        <h1 className="text-3xl font-bold">Pomodoro Timer</h1>
        <p className="text-gray-500 mt-2">Stay focused, one session at a time</p>
      </div>

      <div className="card text-center space-y-8">
        <div className="relative w-64 h-64 mx-auto">
          <svg className="transform -rotate-90 w-64 h-64">
            <circle
              cx="128"
              cy="128"
              r="120"
              stroke="#e5e7eb"
              strokeWidth="8"
              fill="none"
            />
            <circle
              cx="128"
              cy="128"
              r="120"
              stroke="#3b82f6"
              strokeWidth="8"
              fill="none"
              strokeDasharray={2 * Math.PI * 120}
              strokeDashoffset={2 * Math.PI * 120 * (1 - progress / 100)}
              className="transition-all duration-1000"
            />
          </svg>
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="text-6xl font-bold">
              {String(minutes).padStart(2, '0')}:{String(seconds).padStart(2, '0')}
            </div>
          </div>
        </div>

        <div className="flex justify-center gap-4">
          {!isActive || isPaused ? (
            <button
              onClick={handleStart}
              className="btn-primary flex items-center gap-2 text-lg px-8 py-3"
              disabled={startMutation.isPending}
            >
              <Play className="w-6 h-6" />
              {isPaused ? 'Resume' : 'Start'}
            </button>
          ) : (
            <button
              onClick={handlePause}
              className="btn-secondary flex items-center gap-2 text-lg px-8 py-3"
            >
              <Pause className="w-6 h-6" />
              Pause
            </button>
          )}
          <button
            onClick={handleReset}
            className="btn-secondary flex items-center gap-2 text-lg px-8 py-3"
          >
            <RotateCcw className="w-6 h-6" />
            Reset
          </button>
        </div>
      </div>

      {stats && (
        <div className="grid grid-cols-3 gap-4">
          <div className="card text-center">
            <div className="text-3xl font-bold text-primary-600">
              {stats.today_sessions || 0}
            </div>
            <div className="text-sm text-gray-600 mt-1">Today</div>
          </div>
          <div className="card text-center">
            <div className="text-3xl font-bold text-green-600">
              {stats.total_sessions || 0}
            </div>
            <div className="text-sm text-gray-600 mt-1">Total Sessions</div>
          </div>
          <div className="card text-center">
            <div className="text-3xl font-bold text-purple-600">
              {Math.floor((stats.total_focus_time || 0) / 60)}h
            </div>
            <div className="text-sm text-gray-600 mt-1">Focus Time</div>
          </div>
        </div>
      )}
    </div>
  )
}
