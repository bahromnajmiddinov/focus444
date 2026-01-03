# API Examples & Testing Guide

This guide provides examples of how to interact with the ADHD Productivity API.

## Base URL
- Development: `http://localhost:8000/api`
- Production: `https://your-domain.com/api`

## Authentication
Currently using Django Session Authentication. Include session cookie with requests.

## API Endpoints

### 1. User Management

#### Get Current User
```bash
GET /api/users/me/
```

Response:
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "timezone": "UTC",
  "pomodoro_work_duration": 25,
  "theme": "light",
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### Update Profile
```bash
PATCH /api/users/update_profile/
Content-Type: application/json

{
  "first_name": "John",
  "last_name": "Doe",
  "timezone": "America/New_York",
  "pomodoro_work_duration": 30
}
```

### 2. Task Management

#### List All Tasks
```bash
GET /api/tasks/
```

Query Parameters:
- `category`: Filter by category (personal, work, health, etc.)
- `priority`: Filter by priority (critical, high, medium, low)
- `status`: Filter by status (not_started, in_progress, completed)

```bash
GET /api/tasks/?category=work&priority=high
```

#### Create Task
```bash
POST /api/tasks/
Content-Type: application/json

{
  "title": "Complete project proposal",
  "description": "Write and submit the Q1 project proposal",
  "category": "work",
  "priority": "high",
  "estimated_duration": 120,
  "due_date": "2024-01-15T17:00:00Z",
  "tags": "project,deadline,important"
}
```

#### Quick Create Task
```bash
POST /api/tasks/quick_create/
Content-Type: application/json

{
  "title": "Buy groceries"
}
```

#### Complete Task
```bash
POST /api/tasks/1/complete/
```

#### Get Today's Tasks
```bash
GET /api/tasks/today/
```

#### Get Priority Tasks
```bash
GET /api/tasks/priority/
```

### 3. Pomodoro Sessions

#### Start Session
```bash
POST /api/pomodoro/sessions/
Content-Type: application/json

{
  "session_type": "work",
  "planned_duration": 25,
  "task": 1
}
```

Response:
```json
{
  "id": 10,
  "session_type": "work",
  "planned_duration": 25,
  "started_at": "2024-01-10T10:00:00Z"
}
```

#### End Session
```bash
POST /api/pomodoro/sessions/10/end/
Content-Type: application/json

{
  "is_completed": true,
  "focus_quality": 8,
  "notes": "Good focus session"
}
```

#### Add Distraction
```bash
POST /api/pomodoro/sessions/10/add_distraction/
Content-Type: application/json

{
  "content": "Email notification about meeting"
}
```

#### Get Active Session
```bash
GET /api/pomodoro/sessions/active/
```

#### Get Statistics
```bash
GET /api/pomodoro/sessions/stats/
```

Response:
```json
{
  "total_sessions": 45,
  "completed_sessions": 38,
  "total_focus_time": 950,
  "today_sessions": 3,
  "average_focus_quality": 7.8
}
```

#### Get Streak
```bash
GET /api/pomodoro/sessions/streak/
```

### 4. Habit Tracking

#### List Habits
```bash
GET /api/habits/
```

Response:
```json
[
  {
    "id": 1,
    "name": "Morning Exercise",
    "description": "30 minutes of exercise",
    "frequency": "daily",
    "color": "#3B82F6",
    "streak": {
      "current_streak": 7,
      "longest_streak": 15,
      "total_completions": 45
    },
    "completed_today": false
  }
]
```

#### Create Habit
```bash
POST /api/habits/
Content-Type: application/json

{
  "name": "Morning Exercise",
  "description": "30 minutes of exercise",
  "frequency": "daily",
  "category": "health",
  "color": "#3B82F6",
  "reminder_time": "07:00:00"
}
```

#### Complete Habit
```bash
POST /api/habits/1/complete/
Content-Type: application/json

{
  "notes": "Did a great workout!"
}
```

#### Skip Habit
```bash
POST /api/habits/1/skip/
Content-Type: application/json

{
  "notes": "Rest day"
}
```

#### Get Today's Habits
```bash
GET /api/habits/today/
```

#### Get Habit Statistics
```bash
GET /api/habits/stats/
```

### 5. Notes

#### Get Today's Daily Note
```bash
GET /api/notes/daily/today/
```

Response:
```json
{
  "id": 100,
  "date": "2024-01-10",
  "morning_intention": "Focus on completing the project",
  "gratitude": "Grateful for supportive team",
  "wins": "Completed 3 major tasks",
  "challenges": "Struggled with focus in afternoon",
  "evening_reflection": "Good productive day overall",
  "tomorrow_focus": "Review and test new features",
  "mood": "positive",
  "energy_level": 7
}
```

#### Get Daily Note by Date
```bash
GET /api/notes/daily/by_date/?date=2024-01-09
```

#### Update Daily Note
```bash
PATCH /api/notes/daily/100/
Content-Type: application/json

{
  "morning_intention": "Focus on deep work",
  "energy_level": 8
}
```

#### List Regular Notes
```bash
GET /api/notes/
```

#### Create Note
```bash
POST /api/notes/
Content-Type: application/json

{
  "title": "Project Ideas",
  "content": "List of new feature ideas...",
  "tags": "ideas,features,future"
}
```

#### Pin/Unpin Note
```bash
POST /api/notes/1/pin/
```

#### Archive Note
```bash
POST /api/notes/1/archive/
```

### 6. Analytics

#### Get Dashboard Statistics
```bash
GET /api/analytics/dashboard/
```

Response:
```json
{
  "today": {
    "tasks_completed": 5,
    "tasks_total": 8,
    "pomodoros_completed": 4,
    "habits_completed": 3,
    "habits_total": 5
  },
  "week": {
    "tasks_completed": 28,
    "focus_time_minutes": 1050,
    "pomodoros_completed": 42,
    "pomodoros_total": 48
  },
  "habits": {
    "active_streaks": 3,
    "total_habits": 5
  },
  "alerts": {
    "overdue_tasks": 2
  },
  "priority_tasks": [...]
}
```

#### Get Detailed Analytics
```bash
GET /api/analytics/report/?period=week
```

Parameters:
- `period`: week, month, or year

Response:
```json
{
  "tasks": {
    "created": 35,
    "completed": 28,
    "completion_rate": 80,
    "by_category": [...],
    "by_priority": [...]
  },
  "pomodoro": {
    "total_sessions": 48,
    "completed_sessions": 42,
    "total_focus_time": 1050,
    "average_focus_quality": 7.8
  },
  "habits": {
    "total_completions": 145,
    "average_success_rate": 85.5,
    "longest_streaks": [...]
  }
}
```

## Testing with cURL

### Create Task Example
```bash
curl -X POST http://localhost:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -H "Cookie: sessionid=your-session-id" \
  -d '{
    "title": "Test Task",
    "category": "personal",
    "priority": "medium"
  }'
```

### Get Dashboard Stats
```bash
curl http://localhost:8000/api/analytics/dashboard/ \
  -H "Cookie: sessionid=your-session-id"
```

## Testing with Postman

1. **Import Collection**: Create a new collection for the API
2. **Set Base URL**: Add variable `{{base_url}}` = `http://localhost:8000/api`
3. **Authentication**: In collection settings, add session cookie
4. **Create Requests**: Add requests for each endpoint

## Testing with Python

```python
import requests

BASE_URL = "http://localhost:8000/api"
session = requests.Session()

# Login first (if needed)
# session.post(f"{BASE_URL}/auth/login/", data={"username": "...", "password": "..."})

# Create task
response = session.post(
    f"{BASE_URL}/tasks/",
    json={
        "title": "Test Task",
        "category": "work",
        "priority": "high"
    }
)
print(response.json())

# Get dashboard stats
response = session.get(f"{BASE_URL}/analytics/dashboard/")
print(response.json())
```

## Common Response Codes

- `200 OK`: Successful GET, PATCH, PUT
- `201 Created`: Successful POST
- `204 No Content`: Successful DELETE
- `400 Bad Request`: Invalid data
- `401 Unauthorized`: Not authenticated
- `403 Forbidden`: Not authorized
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## Rate Limiting

Currently no rate limiting in development. Production may implement:
- 100 requests per minute per user
- 1000 requests per hour per user

## WebSocket (Pomodoro Timer)

Connect to WebSocket for real-time timer updates:

```javascript
const ws = new WebSocket('ws://localhost:8000/ws/pomodoro/')

ws.onopen = () => {
  console.log('Connected to timer')
}

ws.onmessage = (event) => {
  const data = JSON.parse(event.data)
  console.log('Timer update:', data)
}

// Send timer action
ws.send(JSON.stringify({
  type: 'timer_action',
  action: 'start'
}))
```

## Pagination

List endpoints return paginated results:

```json
{
  "count": 150,
  "next": "http://localhost:8000/api/tasks/?page=2",
  "previous": null,
  "results": [...]
}
```

## Filtering & Ordering

Most list endpoints support:
- **Filtering**: `?category=work&status=in_progress`
- **Search**: `?search=project`
- **Ordering**: `?ordering=-created_at` (prefix with `-` for descending)

## Error Responses

```json
{
  "error": "Task not found",
  "detail": "No Task matches the given query."
}
```

Or validation errors:
```json
{
  "title": ["This field is required."],
  "priority": ["'invalid' is not a valid choice."]
}
```

## Interactive API Documentation

Visit `http://localhost:8000/api/docs/` for interactive Swagger UI documentation where you can:
- Browse all endpoints
- Test requests directly
- See request/response schemas
- Download OpenAPI spec
