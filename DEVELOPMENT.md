# Development Guide

Comprehensive guide for developers working on the ADHD Productivity Application.

## Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [Development Environment](#development-environment)
3. [Code Structure](#code-structure)
4. [Backend Development](#backend-development)
5. [Frontend Development](#frontend-development)
6. [Database](#database)
7. [API Development](#api-development)
8. [Testing](#testing)
9. [Best Practices](#best-practices)
10. [Debugging](#debugging)

## Architecture Overview

### System Architecture
```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   React     │─────▶│   Django     │─────▶│ PostgreSQL  │
│   Frontend  │      │   Backend    │      │  Database   │
│  (Vite)     │      │   (DRF)      │      └─────────────┘
└─────────────┘      └──────────────┘             │
                            │                     │
                            │                     │
                     ┌──────▼──────┐       ┌──────▼──────┐
                     │   Celery    │       │    Redis    │
                     │   Workers   │       │   Cache     │
                     └─────────────┘       └─────────────┘
```

### Tech Stack Details

**Backend:**
- Django 4.2 - Web framework
- Django REST Framework - API
- PostgreSQL - Primary database
- Redis - Caching & task queue
- Celery - Background tasks
- Channels - WebSocket support

**Frontend:**
- React 18 - UI framework
- TypeScript - Type safety
- Vite - Build tool
- TailwindCSS - Styling
- React Query - Data fetching
- React Router - Navigation

## Development Environment

### Required Tools
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Redis 7+
- Git
- Code editor (VS Code recommended)

### Recommended VS Code Extensions
- Python
- Pylance
- ESLint
- Prettier
- Tailwind CSS IntelliSense
- GitLens
- Thunder Client (API testing)

### Environment Variables

**Backend (.env):**
```env
DEBUG=True
SECRET_KEY=dev-secret-key
DATABASE_URL=postgresql://user:pass@localhost:5432/dbname
REDIS_URL=redis://localhost:6379/0
CORS_ALLOWED_ORIGINS=http://localhost:5173
```

**Frontend (.env):**
```env
VITE_API_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
```

## Code Structure

### Backend Structure
```
backend/
├── apps/                    # Django applications
│   ├── users/              # User management
│   │   ├── models.py       # Database models
│   │   ├── views.py        # API views
│   │   ├── serializers.py  # Data serialization
│   │   ├── urls.py         # URL routing
│   │   ├── admin.py        # Admin interface
│   │   └── signals.py      # Django signals
│   ├── tasks/              # Task management
│   ├── pomodoro/           # Timer functionality
│   ├── habits/             # Habit tracking
│   ├── notes/              # Note-taking
│   └── analytics/          # Analytics & reporting
├── config/                 # Django configuration
│   ├── settings.py         # Main settings
│   ├── urls.py             # Root URL config
│   ├── wsgi.py             # WSGI config
│   ├── asgi.py             # ASGI config
│   └── celery.py           # Celery config
└── manage.py               # Django CLI
```

### Frontend Structure
```
frontend/
├── src/
│   ├── components/         # Reusable components
│   │   └── Layout.tsx      # Main layout
│   ├── features/           # Feature modules
│   │   ├── dashboard/      # Dashboard feature
│   │   ├── tasks/          # Tasks feature
│   │   ├── pomodoro/       # Pomodoro feature
│   │   ├── habits/         # Habits feature
│   │   ├── notes/          # Notes feature
│   │   └── analytics/      # Analytics feature
│   ├── services/           # API services
│   │   └── api.ts          # API client
│   ├── types/              # TypeScript types
│   │   └── index.ts        # Type definitions
│   ├── utils/              # Utility functions
│   ├── styles/             # Global styles
│   │   └── index.css       # Main stylesheet
│   ├── App.tsx             # Root component
│   └── main.tsx            # Entry point
├── index.html              # HTML template
├── vite.config.ts          # Vite configuration
└── tailwind.config.js      # Tailwind configuration
```

## Backend Development

### Creating a New Django App

```bash
cd backend
python manage.py startapp myapp
```

Then:
1. Add to `INSTALLED_APPS` in settings.py
2. Create models in `models.py`
3. Create serializers in `serializers.py`
4. Create views in `views.py`
5. Add URLs in `urls.py`
6. Register in admin.py (optional)

### Model Development

Example model:
```python
from django.db import models
from django.conf import settings

class Example(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='examples'
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'examples'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
```

### Creating Migrations

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Show migrations
python manage.py showmigrations

# SQL for migration
python manage.py sqlmigrate myapp 0001
```

### ViewSet Development

Example ViewSet:
```python
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

class ExampleViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ExampleSerializer
    
    def get_queryset(self):
        return Example.objects.filter(user=self.request.user)
    
    @action(detail=True, methods=['post'])
    def custom_action(self, request, pk=None):
        obj = self.get_object()
        # Custom logic
        return Response({'status': 'success'})
```

### Celery Tasks

Creating background tasks:
```python
from celery import shared_task

@shared_task
def process_data():
    # Long-running task
    pass

# Call task
process_data.delay()
```

## Frontend Development

### Creating Components

Example component:
```typescript
import { useState } from 'react'

interface Props {
  title: string
  onAction: () => void
}

export function MyComponent({ title, onAction }: Props) {
  const [isActive, setIsActive] = useState(false)
  
  return (
    <div className="card">
      <h2>{title}</h2>
      <button onClick={onAction} className="btn-primary">
        Action
      </button>
    </div>
  )
}
```

### API Integration

Using React Query:
```typescript
import { useQuery, useMutation } from '@tanstack/react-query'
import { api } from '@/services/api'

function MyFeature() {
  // Fetch data
  const { data, isLoading } = useQuery({
    queryKey: ['items'],
    queryFn: async () => {
      const response = await api.get('/items/')
      return response.data
    },
  })
  
  // Mutation
  const mutation = useMutation({
    mutationFn: (newItem) => api.post('/items/', newItem),
    onSuccess: () => {
      // Refetch or update cache
    },
  })
  
  return (
    // Component JSX
  )
}
```

### Styling with Tailwind

Common patterns:
```tsx
{/* Card */}
<div className="card">
  <h2 className="text-xl font-semibold mb-4">Title</h2>
  <p className="text-gray-600">Content</p>
</div>

{/* Button */}
<button className="btn-primary">
  Click Me
</button>

{/* Input */}
<input 
  type="text"
  className="input"
  placeholder="Enter text..."
/>

{/* Grid */}
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
  {/* Items */}
</div>
```

## Database

### Accessing Django Shell

```bash
python manage.py shell
```

```python
from apps.tasks.models import Task
from apps.users.models import User

# Get user
user = User.objects.first()

# Create task
task = Task.objects.create(
    user=user,
    title="Test Task",
    category="work"
)

# Query
tasks = Task.objects.filter(
    user=user,
    status='in_progress'
)
```

### Database Backup

```bash
# Backup
pg_dump dbname > backup.sql

# Restore
psql dbname < backup.sql
```

## API Development

### Adding New Endpoint

1. **Create Model** (if needed)
2. **Create Serializer**:
```python
class MySerializer(serializers.ModelSerializer):
    class Meta:
        model = MyModel
        fields = '__all__'
```

3. **Create ViewSet**:
```python
class MyViewSet(viewsets.ModelViewSet):
    queryset = MyModel.objects.all()
    serializer_class = MySerializer
```

4. **Add URL**:
```python
router.register(r'mymodel', MyViewSet)
```

5. **Test**: Visit `/api/docs/`

### Custom Actions

```python
@action(detail=True, methods=['post'])
def custom_action(self, request, pk=None):
    obj = self.get_object()
    # Logic here
    return Response({'result': 'success'})
```

Access at: `/api/resource/{id}/custom_action/`

## Testing

### Backend Tests

```python
from django.test import TestCase
from rest_framework.test import APITestCase

class TaskTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='test',
            password='test123'
        )
        self.client.force_authenticate(user=self.user)
    
    def test_create_task(self):
        response = self.client.post('/api/tasks/', {
            'title': 'Test Task',
            'category': 'work'
        })
        self.assertEqual(response.status_code, 201)

# Run tests
python manage.py test
```

### Frontend Tests (Future)

```typescript
import { render, screen } from '@testing-library/react'

test('renders component', () => {
  render(<MyComponent />)
  expect(screen.getByText('Hello')).toBeInTheDocument()
})
```

## Best Practices

### Python/Django

1. **Use Type Hints**:
```python
def process_task(task_id: int) -> Task:
    return Task.objects.get(id=task_id)
```

2. **Use Managers for Complex Queries**:
```python
class TaskManager(models.Manager):
    def get_priority_tasks(self, user):
        return self.filter(
            user=user,
            priority__in=['critical', 'high']
        )
```

3. **Use Signals Carefully**:
```python
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
```

### TypeScript/React

1. **Define Interfaces**:
```typescript
interface Task {
  id: number
  title: string
  completed: boolean
}
```

2. **Use Custom Hooks**:
```typescript
function useTasks() {
  return useQuery<Task[]>({
    queryKey: ['tasks'],
    queryFn: fetchTasks,
  })
}
```

3. **Memoize Expensive Computations**:
```typescript
const filteredTasks = useMemo(() => 
  tasks.filter(t => t.completed),
  [tasks]
)
```

## Debugging

### Backend Debugging

**Django Debug Toolbar**:
```bash
pip install django-debug-toolbar
```

Add to settings.py and middleware.

**Print Debugging**:
```python
import pdb; pdb.set_trace()  # Breakpoint
print(f"Debug: {variable}")  # Console output
```

**Logging**:
```python
import logging
logger = logging.getLogger(__name__)

logger.info("Info message")
logger.error("Error message")
```

### Frontend Debugging

**Console Logging**:
```typescript
console.log('Debug:', data)
console.error('Error:', error)
console.table(array)
```

**React DevTools**: Install browser extension

**Network Tab**: Monitor API calls

## Performance Optimization

### Backend

1. **Database Query Optimization**:
```python
# Use select_related for ForeignKey
tasks = Task.objects.select_related('user').all()

# Use prefetch_related for ManyToMany
habits = Habit.objects.prefetch_related('completions').all()

# Use only() to limit fields
tasks = Task.objects.only('id', 'title')
```

2. **Caching**:
```python
from django.core.cache import cache

result = cache.get('key')
if not result:
    result = expensive_operation()
    cache.set('key', result, 3600)
```

3. **Pagination**:
```python
from rest_framework.pagination import PageNumberPagination

class CustomPagination(PageNumberPagination):
    page_size = 50
```

### Frontend

1. **Code Splitting**:
```typescript
const Dashboard = lazy(() => import('./features/dashboard/Dashboard'))
```

2. **Memoization**:
```typescript
const MemoizedComponent = memo(MyComponent)
```

3. **Query Optimization**:
```typescript
useQuery({
  queryKey: ['tasks'],
  queryFn: fetchTasks,
  staleTime: 5 * 60 * 1000, // 5 minutes
})
```

## Useful Commands

### Django
```bash
# Shell
python manage.py shell

# Create superuser
python manage.py createsuperuser

# Database shell
python manage.py dbshell

# Show URLs
python manage.py show_urls

# Check deployment
python manage.py check --deploy
```

### Git
```bash
# Feature branch
git checkout -b feature/new-feature

# Commit
git add .
git commit -m "feat: add new feature"

# Push
git push origin feature/new-feature

# Update from main
git fetch origin
git rebase origin/main
```

## Resources

### Documentation
- [Django Docs](https://docs.djangoproject.com/)
- [DRF Docs](https://www.django-rest-framework.org/)
- [React Docs](https://react.dev/)
- [TypeScript Docs](https://www.typescriptlang.org/)
- [Tailwind Docs](https://tailwindcss.com/)

### Learning
- Django for APIs book
- React TypeScript Cheatsheet
- Tailwind Components

## Getting Help

1. Check existing documentation
2. Search GitHub issues
3. Ask in discussions
4. Contact maintainers

---

Happy coding! Remember to commit often and write meaningful commit messages. 🚀
