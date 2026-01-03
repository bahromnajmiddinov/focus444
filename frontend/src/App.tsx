import { Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Dashboard from './features/dashboard/Dashboard'
import Tasks from './features/tasks/Tasks'
import Pomodoro from './features/pomodoro/Pomodoro'
import Habits from './features/habits/Habits'
import Notes from './features/notes/Notes'
import Analytics from './features/analytics/Analytics'

function App() {
  return (
    <Routes>
      <Route path="/" element={<Layout />}>
        <Route index element={<Dashboard />} />
        <Route path="tasks" element={<Tasks />} />
        <Route path="pomodoro" element={<Pomodoro />} />
        <Route path="habits" element={<Habits />} />
        <Route path="notes" element={<Notes />} />
        <Route path="analytics" element={<Analytics />} />
      </Route>
    </Routes>
  )
}

export default App
