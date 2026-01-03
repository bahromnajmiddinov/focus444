import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { notesApi } from '@/services/api'
import { Calendar } from 'lucide-react'
import toast from 'react-hot-toast'
import type { DailyNote } from '@/types'
import { useState } from 'react'

export default function Notes() {
  const queryClient = useQueryClient()
  const [note, setNote] = useState<Partial<DailyNote>>({})

  const { data: dailyNote, isLoading } = useQuery<DailyNote>({
    queryKey: ['daily-note-today'],
    queryFn: async () => {
      const response = await notesApi.getDailyToday()
      setNote(response.data)
      return response.data
    },
  })

  const updateMutation = useMutation({
    mutationFn: (data: Partial<DailyNote>) => 
      notesApi.updateDaily(dailyNote!.id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['daily-note-today'] })
      toast.success('Note saved!')
    },
  })

  const handleUpdate = (field: keyof DailyNote, value: string) => {
    const updatedNote = { ...note, [field]: value }
    setNote(updatedNote)
  }

  const handleSave = () => {
    if (dailyNote) {
      updateMutation.mutate(note)
    }
  }

  if (isLoading) {
    return <div className="text-center py-12">Loading today's note...</div>
  }

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">Daily Note</h1>
          <p className="text-gray-500 mt-1 flex items-center gap-2">
            <Calendar className="w-4 h-4" />
            {new Date().toLocaleDateString('en-US', { 
              weekday: 'long', 
              year: 'numeric', 
              month: 'long', 
              day: 'numeric' 
            })}
          </p>
        </div>
        <button
          onClick={handleSave}
          className="btn-primary"
          disabled={updateMutation.isPending}
        >
          {updateMutation.isPending ? 'Saving...' : 'Save'}
        </button>
      </div>

      <div className="space-y-6">
        <div className="card">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            🌅 Morning Intention
          </label>
          <textarea
            value={note.morning_intention || ''}
            onChange={(e) => handleUpdate('morning_intention', e.target.value)}
            className="input min-h-[100px] resize-none"
            placeholder="What would you like to focus on today?"
          />
        </div>

        <div className="card">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            🙏 Gratitude
          </label>
          <textarea
            value={note.gratitude || ''}
            onChange={(e) => handleUpdate('gratitude', e.target.value)}
            className="input min-h-[80px] resize-none"
            placeholder="What are you grateful for today?"
          />
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="card">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              🎉 Wins Today
            </label>
            <textarea
              value={note.wins || ''}
              onChange={(e) => handleUpdate('wins', e.target.value)}
              className="input min-h-[100px] resize-none"
              placeholder="Celebrate your achievements!"
            />
          </div>

          <div className="card">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              💪 Challenges
            </label>
            <textarea
              value={note.challenges || ''}
              onChange={(e) => handleUpdate('challenges', e.target.value)}
              className="input min-h-[100px] resize-none"
              placeholder="What was difficult today?"
            />
          </div>
        </div>

        <div className="card">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            🌙 Evening Reflection
          </label>
          <textarea
            value={note.evening_reflection || ''}
            onChange={(e) => handleUpdate('evening_reflection', e.target.value)}
            className="input min-h-[120px] resize-none"
            placeholder="How was your day? What did you learn?"
          />
        </div>

        <div className="card">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            ➡️ Tomorrow's Focus
          </label>
          <textarea
            value={note.tomorrow_focus || ''}
            onChange={(e) => handleUpdate('tomorrow_focus', e.target.value)}
            className="input min-h-[80px] resize-none"
            placeholder="What will you focus on tomorrow?"
          />
        </div>

        <div className="card">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            📝 Free Form Notes
          </label>
          <textarea
            value={note.free_form || ''}
            onChange={(e) => handleUpdate('free_form', e.target.value)}
            className="input min-h-[150px] resize-none"
            placeholder="Any other thoughts or notes..."
          />
        </div>
      </div>
    </div>
  )
}
