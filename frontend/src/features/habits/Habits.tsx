import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { habitsApi } from '@/services/api'
import { CheckCircle2, Circle, Flame } from 'lucide-react'
import toast from 'react-hot-toast'
import type { Habit } from '@/types'

export default function Habits() {
  const queryClient = useQueryClient()

  const { data: habits, isLoading } = useQuery<Habit[]>({
    queryKey: ['habits'],
    queryFn: async () => {
      const response = await habitsApi.getToday()
      return response.data.results || response.data
    },
  })

  const completeMutation = useMutation({
    mutationFn: (id: number) => habitsApi.complete(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['habits'] })
      toast.success('Habit completed! Keep it up! 🔥')
    },
  })

  if (isLoading) {
    return <div className="text-center py-12">Loading habits...</div>
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold">Habits</h1>
        <p className="text-gray-500 mt-1">Build consistency, one day at a time</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {habits && habits.length > 0 ? (
          habits.map((habit) => (
            <div
              key={habit.id}
              className="card hover:shadow-md transition-shadow"
              style={{ borderLeft: `4px solid ${habit.color}` }}
            >
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <h3 className="font-semibold text-lg">{habit.name}</h3>
                  {habit.description && (
                    <p className="text-gray-600 text-sm mt-1">{habit.description}</p>
                  )}
                  <div className="flex items-center gap-2 mt-3">
                    <Flame className="w-4 h-4 text-orange-500" />
                    <span className="text-sm font-medium">
                      {habit.streak.current_streak} day streak
                    </span>
                    <span className="text-xs text-gray-500">
                      (best: {habit.streak.longest_streak})
                    </span>
                  </div>
                </div>
                <button
                  onClick={() => !habit.completed_today && completeMutation.mutate(habit.id)}
                  disabled={habit.completed_today || completeMutation.isPending}
                  className={`transition-all ${
                    habit.completed_today
                      ? 'text-green-600 cursor-default'
                      : 'text-gray-400 hover:text-green-600 hover:scale-110'
                  }`}
                >
                  {habit.completed_today ? (
                    <CheckCircle2 className="w-8 h-8" />
                  ) : (
                    <Circle className="w-8 h-8" />
                  )}
                </button>
              </div>
            </div>
          ))
        ) : (
          <div className="col-span-2 card text-center py-12">
            <p className="text-gray-500">No habits yet. Create one to start building consistency! 🎯</p>
          </div>
        )}
      </div>
    </div>
  )
}
