import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { tasksApi } from '@/services/api'
import { Plus, CheckCircle2 } from 'lucide-react'
import toast from 'react-hot-toast'
import type { Task } from '@/types'

export default function Tasks() {
  const [showQuickAdd, setShowQuickAdd] = useState(false)
  const [quickTaskTitle, setQuickTaskTitle] = useState('')
  const queryClient = useQueryClient()

  const { data: tasks, isLoading } = useQuery<Task[]>({
    queryKey: ['tasks'],
    queryFn: async () => {
      const response = await tasksApi.getAll()
      return response.data.results || response.data
    },
  })

  const createMutation = useMutation({
    mutationFn: (title: string) => tasksApi.quickCreate({ title }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tasks'] })
      setQuickTaskTitle('')
      setShowQuickAdd(false)
      toast.success('Task created!')
    },
  })

  const completeMutation = useMutation({
    mutationFn: (id: number) => tasksApi.complete(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tasks'] })
      toast.success('Task completed! 🎉')
    },
  })

  const handleQuickAdd = (e: React.FormEvent) => {
    e.preventDefault()
    if (quickTaskTitle.trim()) {
      createMutation.mutate(quickTaskTitle)
    }
  }

  if (isLoading) {
    return <div className="text-center py-12">Loading tasks...</div>
  }

  const activeTasks = tasks?.filter(t => t.status !== 'completed' && t.status !== 'abandoned') || []

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">Tasks</h1>
          <p className="text-gray-500 mt-1">{activeTasks.length} active tasks</p>
        </div>
        <button
          onClick={() => setShowQuickAdd(true)}
          className="btn-primary flex items-center gap-2"
        >
          <Plus className="w-5 h-5" />
          Quick Add
        </button>
      </div>

      {showQuickAdd && (
        <form onSubmit={handleQuickAdd} className="card">
          <input
            type="text"
            value={quickTaskTitle}
            onChange={(e) => setQuickTaskTitle(e.target.value)}
            placeholder="What needs to be done?"
            className="input"
            autoFocus
          />
          <div className="flex gap-2 mt-3">
            <button type="submit" className="btn-primary" disabled={createMutation.isPending}>
              Create Task
            </button>
            <button
              type="button"
              onClick={() => {
                setShowQuickAdd(false)
                setQuickTaskTitle('')
              }}
              className="btn-secondary"
            >
              Cancel
            </button>
          </div>
        </form>
      )}

      <div className="space-y-3">
        {activeTasks.length === 0 ? (
          <div className="card text-center py-12">
            <p className="text-gray-500">No active tasks. Add one to get started! ✨</p>
          </div>
        ) : (
          activeTasks.map((task) => (
            <div key={task.id} className="card flex items-start gap-4 hover:shadow-md transition-shadow">
              <button
                onClick={() => completeMutation.mutate(task.id)}
                className="mt-1 text-gray-400 hover:text-green-600 transition-colors"
              >
                <CheckCircle2 className="w-6 h-6" />
              </button>
              <div className="flex-1">
                <h3 className="font-semibold text-lg">{task.title}</h3>
                {task.description && (
                  <p className="text-gray-600 mt-1">{task.description}</p>
                )}
                <div className="flex items-center gap-3 mt-2">
                  <span className={`text-xs px-2 py-1 rounded-full ${
                    task.priority === 'critical' ? 'bg-red-100 text-red-700' :
                    task.priority === 'high' ? 'bg-orange-100 text-orange-700' :
                    task.priority === 'medium' ? 'bg-yellow-100 text-yellow-700' :
                    'bg-gray-100 text-gray-700'
                  }`}>
                    {task.priority}
                  </span>
                  <span className="text-xs text-gray-500">{task.category}</span>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}
