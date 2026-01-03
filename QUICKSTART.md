# Quick Start Guide

Get up and running with the ADHD Productivity App in 5 minutes!

## Prerequisites

- Python 3.11+ installed
- Node.js 18+ installed
- PostgreSQL 14+ (or use SQLite for quick testing)
- Redis (optional for development)

## Option 1: Automated Setup (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd adhd-productivity

# Run setup script
./setup.sh

# Follow the prompts
```

The script will:
- ✅ Create virtual environments
- ✅ Install all dependencies
- ✅ Set up environment files
- ✅ Run database migrations
- ✅ Offer to create a superuser

## Option 2: Manual Setup

### Step 1: Backend Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Edit .env with your settings (optional for quick start)
# By default, it will use SQLite

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start server
python manage.py runserver
```

Backend will be available at: `http://localhost:8000`

### Step 2: Frontend Setup

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env

# Start development server
npm run dev
```

Frontend will be available at: `http://localhost:5173`

## Option 3: Docker (Simplest)

```bash
# Start all services
docker-compose up -d

# Run migrations
docker-compose exec backend python manage.py migrate

# Create superuser
docker-compose exec backend python manage.py createsuperuser

# Access the app
# Frontend: http://localhost:5173
# Backend: http://localhost:8000
```

## First Steps

1. **Access the Frontend**: Open `http://localhost:5173`

2. **Create Your First Task**:
   - Click "Tasks" in sidebar
   - Click "Quick Add"
   - Enter task title
   - Click "Create Task"

3. **Try the Pomodoro Timer**:
   - Click "Pomodoro" in sidebar
   - Click "Start"
   - Focus for 25 minutes!

4. **Add a Habit**:
   - Click "Habits" in sidebar
   - Click "Add Habit" (coming soon in UI)
   - Or use the API docs at `http://localhost:8000/api/docs`

5. **Write Your Daily Note**:
   - Click "Notes" in sidebar
   - Fill in your morning intention
   - Add gratitude entries
   - Save your note

6. **Check Your Progress**:
   - Click "Dashboard" to see your stats
   - Click "Analytics" for detailed reports

## Explore the Admin Panel

1. Visit: `http://localhost:8000/admin`
2. Login with your superuser credentials
3. Explore:
   - Tasks management
   - Habit tracking
   - User preferences
   - Pomodoro sessions

## API Documentation

Interactive API documentation is available at:
- Swagger UI: `http://localhost:8000/api/docs/`
- OpenAPI Schema: `http://localhost:8000/api/schema/`

## Testing the API

### Using curl:

```bash
# Get dashboard stats (replace session-id)
curl -X GET http://localhost:8000/api/analytics/dashboard/ \
  -H "Cookie: sessionid=your-session-id"
```

### Using Python:

```python
import requests

session = requests.Session()
# Login first if needed

# Create a task
response = session.post(
    'http://localhost:8000/api/tasks/',
    json={
        'title': 'My First Task',
        'category': 'personal',
        'priority': 'high'
    }
)
print(response.json())
```

## Development Workflow

### Backend Changes

```bash
cd backend
source venv/bin/activate

# Make changes to code
# Run migrations if models changed
python manage.py makemigrations
python manage.py migrate

# Restart server
python manage.py runserver
```

### Frontend Changes

```bash
cd frontend

# Make changes to code
# Vite will hot-reload automatically
npm run dev
```

## Optional: Background Tasks (Celery)

For habit reminders and scheduled tasks:

### Terminal 3:
```bash
cd backend
source venv/bin/activate
celery -A config worker -l info
```

### Terminal 4:
```bash
cd backend
source venv/bin/activate
celery -A config beat -l info
```

## Common Commands

### Backend
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run tests
python manage.py test

# Collect static files
python manage.py collectstatic

# Shell
python manage.py shell
```

### Frontend
```bash
# Development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint code
npm run lint
```

### Docker
```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild images
docker-compose build
```

## Troubleshooting

### Port Already in Use

**Backend (8000)**:
```bash
# Find process
lsof -i :8000

# Kill process
kill -9 <PID>
```

**Frontend (5173)**:
```bash
# Find process
lsof -i :5173

# Kill process
kill -9 <PID>
```

### Database Connection Error

If using PostgreSQL:
1. Ensure PostgreSQL is running
2. Check DATABASE_URL in .env
3. Verify credentials

Or switch to SQLite for quick testing:
```python
# In .env, comment out DATABASE_URL
# Django will use default SQLite
```

### Module Not Found

Backend:
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

Frontend:
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### CORS Errors

1. Check `CORS_ALLOWED_ORIGINS` in backend/.env
2. Ensure frontend URL is included
3. Restart backend server

### Migrations Conflict

```bash
cd backend
python manage.py migrate --fake
python manage.py migrate
```

## Next Steps

1. **Read the Documentation**:
   - README.md - Full overview
   - DEPLOYMENT.md - Deployment guide
   - CONTRIBUTING.md - How to contribute
   - API_EXAMPLES.md - API usage examples

2. **Explore the Code**:
   - Backend: `/backend/apps/` - Django apps
   - Frontend: `/frontend/src/features/` - React features

3. **Customize**:
   - Modify themes in TailwindCSS config
   - Add new features
   - Adjust Pomodoro durations
   - Create custom habit categories

4. **Deploy**:
   - Follow DEPLOYMENT.md
   - Deploy to Railway/Render (backend)
   - Deploy to Vercel (frontend)

## Getting Help

- 📖 Check documentation in `/docs`
- 🐛 Report issues on GitHub
- 💬 Start a discussion
- 📧 Contact maintainers

## Pro Tips

1. **Use Quick Capture**: Press `Ctrl+K` (coming soon) for quick task entry
2. **Keyboard Shortcuts**: Navigate faster with keyboard
3. **Daily Review**: Check dashboard every morning
4. **Habit Stacking**: Link related habits together
5. **Break Tasks Down**: Keep tasks small and manageable
6. **Celebrate Wins**: Mark completed tasks and enjoy the animations!

---

You're all set! Start building better productivity habits today. 🚀

Remember: Progress over perfection. Small wins count! 💙
