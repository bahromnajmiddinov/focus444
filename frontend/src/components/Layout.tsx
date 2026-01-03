import { Outlet, NavLink } from 'react-router-dom'
import { 
  LayoutDashboard, 
  CheckSquare, 
  Timer, 
  Target, 
  FileText, 
  BarChart3 
} from 'lucide-react'

const navigation = [
  { name: 'Dashboard', to: '/', icon: LayoutDashboard },
  { name: 'Tasks', to: '/tasks', icon: CheckSquare },
  { name: 'Pomodoro', to: '/pomodoro', icon: Timer },
  { name: 'Habits', to: '/habits', icon: Target },
  { name: 'Notes', to: '/notes', icon: FileText },
  { name: 'Analytics', to: '/analytics', icon: BarChart3 },
]

export default function Layout() {
  return (
    <div className="min-h-screen flex">
      <aside className="w-64 bg-white border-r border-gray-200 fixed h-full">
        <div className="p-6">
          <h1 className="text-2xl font-bold text-primary-600">
            Focus Flow
          </h1>
          <p className="text-sm text-gray-500 mt-1">
            ADHD-Optimized Productivity
          </p>
        </div>
        
        <nav className="px-3 space-y-1">
          {navigation.map((item) => (
            <NavLink
              key={item.name}
              to={item.to}
              end={item.to === '/'}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3 py-2 rounded-lg transition-colors ${
                  isActive
                    ? 'bg-primary-50 text-primary-700 font-medium'
                    : 'text-gray-700 hover:bg-gray-50'
                }`
              }
            >
              <item.icon className="w-5 h-5" />
              {item.name}
            </NavLink>
          ))}
        </nav>
      </aside>

      <main className="flex-1 ml-64">
        <div className="max-w-7xl mx-auto p-8">
          <Outlet />
        </div>
      </main>
    </div>
  )
}
