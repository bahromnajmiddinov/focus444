# ADHD-Optimized Productivity Application

A comprehensive productivity application specifically designed for individuals with ADHD, featuring task management, Pomodoro timers, habit tracking, daily notes, and analytics.

## 🎯 Core Features (MVP - Phase 1)

### ✅ Task Management
- Quick capture for rapid task entry
- Categories: Personal, Work, Health, Learning, Creative, Administrative
- Priority levels and status tracking
- Subtasks and dependencies
- Due dates and reminders
- Rich descriptions and tags

### ⏱️ Pomodoro Timer
- Customizable work/break intervals
- Session tracking with focus quality ratings
- Distraction capture during sessions
- Completion statistics
- Streak tracking

### 🎯 Habit Tracking
- Custom habits with flexible frequencies
- Daily streaks with freeze days (Duolingo-style)
- Visual streak calendars
- Success rate analysis
- Reminder system

### 📝 Daily Notes
- Morning intention setting
- Evening reflections
- Gratitude journaling
- Wins and challenges tracking
- Tomorrow's focus planning
- Mood and energy tracking

### 📊 Analytics Dashboard
- Real-time productivity stats
- Task completion rates
- Focus time tracking
- Habit consistency metrics
- Weekly and monthly reports

## 🏗️ Tech Stack

### Backend
- **Framework**: Django 4.2 + Django REST Framework
- **Database**: PostgreSQL
- **Task Queue**: Celery + Redis
- **WebSockets**: Django Channels
- **API Docs**: drf-spectacular (OpenAPI/Swagger)

### Frontend
- **Framework**: React 18 + TypeScript
- **Build Tool**: Vite
- **Styling**: TailwindCSS
- **State Management**: React Query + Context API
- **UI Components**: Headless UI + Custom Components

### Infrastructure
- **Backend Hosting**: Railway / Render
- **Frontend Hosting**: Vercel
- **Database**: PostgreSQL (managed)
- **Cache/Queue**: Redis (managed)

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Redis 7+

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env with your configuration

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Setup environment variables
cp .env.example .env
# Edit .env with your configuration

# Run development server
npm run dev
```

### Running Celery (for background tasks)

```bash
cd backend

# Start Celery worker
celery -A config worker -l info

# Start Celery beat (scheduler)
celery -A config beat -l info
```

### Running with Docker (Coming Soon)

```bash
docker-compose up
```

## 📚 API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/api/docs/`
- OpenAPI Schema: `http://localhost:8000/api/schema/`

## 🎨 Design Principles

### ADHD-Optimized Features
- **Minimal Friction**: Quick capture, one-click actions
- **Visual Clarity**: Clean UI, clear hierarchy, no clutter
- **Flexible Systems**: Guilt-free rescheduling, streak recovery
- **Positive Reinforcement**: Celebration animations, encouraging messages
- **Executive Function Support**: Task initiation prompts, transition warnings
- **Time Awareness**: Visual timers, duration estimates

### User Experience
- **Fast Performance**: < 100ms response times
- **Offline-First**: Local storage with cloud sync
- **Responsive Design**: Works on all devices
- **Accessibility**: WCAG 2.1 AA compliant
- **Privacy-First**: End-to-end encryption, no data selling

## 🗂️ Project Structure

```
.
├── backend/
│   ├── apps/
│   │   ├── analytics/    # Dashboard and reporting
│   │   ├── habits/       # Habit tracking
│   │   ├── notes/        # Daily notes and journaling
│   │   ├── pomodoro/     # Timer and focus sessions
│   │   ├── tasks/        # Task management
│   │   └── users/        # User auth and preferences
│   ├── config/           # Django settings
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── features/     # Feature modules
│   │   ├── hooks/        # Custom React hooks
│   │   ├── services/     # API services
│   │   ├── types/        # TypeScript types
│   │   └── utils/        # Utility functions
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## 📋 API Endpoints

### Tasks
- `GET /api/tasks/` - List all tasks
- `POST /api/tasks/` - Create task
- `GET /api/tasks/{id}/` - Get task details
- `PATCH /api/tasks/{id}/` - Update task
- `DELETE /api/tasks/{id}/` - Delete task
- `POST /api/tasks/quick_create/` - Quick capture
- `POST /api/tasks/{id}/complete/` - Complete task
- `GET /api/tasks/today/` - Today's tasks
- `GET /api/tasks/priority/` - Priority tasks

### Pomodoro
- `GET /api/pomodoro/sessions/` - List sessions
- `POST /api/pomodoro/sessions/` - Start session
- `POST /api/pomodoro/sessions/{id}/end/` - End session
- `POST /api/pomodoro/sessions/{id}/add_distraction/` - Log distraction
- `GET /api/pomodoro/sessions/active/` - Get active session
- `GET /api/pomodoro/sessions/stats/` - Get statistics
- `GET /api/pomodoro/sessions/streak/` - Get streak info

### Habits
- `GET /api/habits/` - List habits
- `POST /api/habits/` - Create habit
- `POST /api/habits/{id}/complete/` - Mark complete
- `POST /api/habits/{id}/skip/` - Skip habit
- `GET /api/habits/today/` - Today's habits
- `GET /api/habits/stats/` - Get statistics

### Notes
- `GET /api/notes/daily/today/` - Today's daily note
- `GET /api/notes/daily/by_date/` - Get note by date
- `PATCH /api/notes/daily/{id}/` - Update daily note
- `GET /api/notes/` - List notes
- `POST /api/notes/` - Create note
- `POST /api/notes/{id}/pin/` - Pin/unpin note
- `POST /api/notes/{id}/archive/` - Archive note

### Analytics
- `GET /api/analytics/dashboard/` - Dashboard statistics
- `GET /api/analytics/report/` - Detailed analytics report

### Users
- `GET /api/users/me/` - Get current user
- `PATCH /api/users/update_profile/` - Update profile
- `PATCH /api/users/update_preferences/` - Update preferences

## 🔐 Authentication

Currently using Django Session Authentication. Token-based auth (JWT) will be added in Phase 2.

## 🧪 Testing

```bash
# Backend tests
cd backend
python manage.py test

# Frontend tests
cd frontend
npm run test
```

## 📦 Deployment

### Backend (Railway/Render)
1. Connect your GitHub repository
2. Set environment variables
3. Deploy from `main` branch
4. Run migrations: `python manage.py migrate`

### Frontend (Vercel)
1. Connect your GitHub repository
2. Set build command: `npm run build`
3. Set output directory: `dist`
4. Deploy from `main` branch

## 🛣️ Roadmap

### Phase 2
- [ ] Advanced calendar views and time blocking
- [ ] Full streak system (weekly, monthly, yearly)
- [ ] Gamification (achievements, levels, XP)
- [ ] Cross-platform sync
- [ ] JWT authentication

### Phase 3
- [ ] AI-powered insights (Claude API integration)
- [ ] Advanced scheduling algorithms
- [ ] External calendar integrations
- [ ] Collaboration features

### Phase 4
- [ ] Voice features and NLP
- [ ] Mobile apps (iOS/Android)
- [ ] Wearable integration
- [ ] API for third-party extensions

## 🤝 Contributing

Contributions are welcome! Please read our contributing guidelines before submitting PRs.

## 📄 License

This project is licensed under the MIT License.

## 💬 Support

For questions and support, please open an issue on GitHub.

## 🙏 Acknowledgments

Built with love for the ADHD community. This app aims to work with your brain, not against it.

---

**Note**: This is an MVP (Phase 1) implementation. Features from Phase 2+ are planned for future releases.
