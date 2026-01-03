# Contributing Guide

Thank you for your interest in contributing to the ADHD-Optimized Productivity Application! This guide will help you get started.

## Code of Conduct

This project is built with empathy and understanding for the ADHD community. We expect all contributors to:
- Be respectful and inclusive
- Provide constructive feedback
- Focus on what's best for the community
- Show empathy towards other community members

## Getting Started

### Development Setup

1. **Fork and Clone**
```bash
git clone https://github.com/your-username/adhd-productivity.git
cd adhd-productivity
```

2. **Backend Setup**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

3. **Frontend Setup**
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

4. **Redis & Celery** (Optional for development)
```bash
# Start Redis
redis-server

# In backend directory
celery -A config worker -l info
celery -A config beat -l info
```

## Project Structure

```
.
├── backend/
│   ├── apps/           # Django apps
│   ├── config/         # Django settings
│   └── manage.py
├── frontend/
│   └── src/
│       ├── components/ # Reusable UI components
│       ├── features/   # Feature-specific components
│       ├── services/   # API services
│       ├── types/      # TypeScript types
│       └── utils/      # Utility functions
└── docs/
```

## Development Workflow

### Branch Naming
- Features: `feature/description`
- Bugfixes: `fix/description`
- Docs: `docs/description`
- Refactor: `refactor/description`

### Commit Messages
Follow conventional commits:
```
feat: add habit streak freeze days
fix: resolve timer not stopping issue
docs: update deployment guide
refactor: simplify task query logic
```

### Pull Request Process

1. **Create a branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes**
   - Write clean, readable code
   - Follow existing code style
   - Add comments for complex logic
   - Update documentation if needed

3. **Test your changes**
```bash
# Backend tests
python manage.py test

# Frontend tests (if applicable)
npm run test
```

4. **Commit and push**
```bash
git add .
git commit -m "feat: your feature description"
git push origin feature/your-feature-name
```

5. **Create Pull Request**
   - Provide clear description
   - Reference related issues
   - Add screenshots for UI changes
   - Request review

## Code Style Guidelines

### Python (Backend)
- Follow PEP 8
- Use type hints where applicable
- Write docstrings for complex functions
- Keep functions focused and small
- Use meaningful variable names

Example:
```python
def calculate_streak(user: User, habit: Habit) -> int:
    """
    Calculate current streak for a habit.
    
    Args:
        user: The user object
        habit: The habit to calculate streak for
        
    Returns:
        Current streak count as integer
    """
    # Implementation
    pass
```

### TypeScript (Frontend)
- Use TypeScript strictly
- Define interfaces for data structures
- Use functional components with hooks
- Follow React best practices
- Keep components focused and reusable

Example:
```typescript
interface TaskCardProps {
  task: Task
  onComplete: (id: number) => void
}

export function TaskCard({ task, onComplete }: TaskCardProps) {
  // Implementation
}
```

### CSS/Styling
- Use Tailwind utility classes
- Create reusable component classes when needed
- Follow mobile-first approach
- Maintain consistency with design system

## Testing Guidelines

### Backend Tests
```python
from django.test import TestCase
from apps.tasks.models import Task

class TaskModelTest(TestCase):
    def test_task_creation(self):
        task = Task.objects.create(
            title="Test Task",
            user=self.user
        )
        self.assertEqual(task.title, "Test Task")
```

### Frontend Tests (Future)
- Unit tests for utilities
- Component tests with React Testing Library
- Integration tests for critical flows

## Documentation

- Update README.md for feature changes
- Add inline comments for complex logic
- Update API documentation
- Include examples where helpful

## ADHD-Friendly Contribution Tips

We understand that contributing can be overwhelming, especially for those with ADHD:

### Breaking It Down
- **Start Small**: Fix typos, improve docs, add comments
- **One Thing at a Time**: Focus on one issue or feature
- **Ask Questions**: No question is too small
- **Take Breaks**: It's okay to step away

### Time Management
- **Set Timers**: Use Pomodoro technique
- **Define Clear Goals**: What will you accomplish today?
- **Celebrate Progress**: Every commit counts!

### Getting Unstuck
- Open an issue asking for help
- Join community discussions
- Review similar implementations
- Break the problem into smaller parts

## Feature Requests

When requesting features:
1. Check if it already exists
2. Describe the problem it solves
3. Explain why it's useful for ADHD users
4. Provide examples or mockups
5. Consider implementation complexity

## Bug Reports

Include:
- **Description**: What happened?
- **Expected**: What should happen?
- **Steps to Reproduce**: How to recreate?
- **Environment**: Browser/OS version
- **Screenshots**: If applicable

## Areas Needing Help

### High Priority
- [ ] Mobile responsiveness improvements
- [ ] Accessibility enhancements
- [ ] Performance optimizations
- [ ] Test coverage

### Medium Priority
- [ ] Additional habit frequencies
- [ ] Task templates
- [ ] Export/import features
- [ ] Dark mode improvements

### Future Enhancements
- [ ] Calendar integrations
- [ ] Voice input
- [ ] Mobile apps
- [ ] AI insights

## Review Process

1. **Code Review**: Maintainers review for quality
2. **Testing**: Ensure tests pass
3. **Discussion**: Address feedback
4. **Approval**: Merge when ready

## Questions?

- Open a GitHub issue
- Start a discussion
- Check existing documentation

## Recognition

Contributors will be:
- Added to CONTRIBUTORS.md
- Mentioned in release notes
- Celebrated in community updates

## License

By contributing, you agree that your contributions will be licensed under the project's MIT License.

---

Thank you for making productivity tools more accessible and ADHD-friendly! Every contribution makes a difference. 💙
