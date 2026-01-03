from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from django.db.models import Count, Sum, Avg, Q
from datetime import timedelta
from apps.tasks.models import Task
from apps.pomodoro.models import PomodoroSession
from apps.habits.models import Habit, HabitCompletion

class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user = request.user
        today = timezone.now().date()
        week_ago = today - timedelta(days=7)
        month_ago = today - timedelta(days=30)
        
        tasks_today = Task.objects.filter(
            user=user,
            due_date__date=today
        )
        
        tasks_completed_today = tasks_today.filter(status='completed').count()
        tasks_total_today = tasks_today.count()
        
        tasks_completed_week = Task.objects.filter(
            user=user,
            completed_at__date__gte=week_ago,
            status='completed'
        ).count()
        
        pomodoros_today = PomodoroSession.objects.filter(
            user=user,
            started_at__date=today,
            is_completed=True
        ).count()
        
        pomodoros_week = PomodoroSession.objects.filter(
            user=user,
            started_at__date__gte=week_ago
        )
        
        total_focus_time_week = pomodoros_week.aggregate(
            total=Sum('actual_duration')
        )['total'] or 0
        
        habits = Habit.objects.filter(user=user, is_active=True)
        habits_completed_today = sum(
            1 for habit in habits
            if HabitCompletion.objects.filter(
                habit=habit,
                date=today,
                skipped=False
            ).exists()
        )
        
        active_streaks = sum(1 for habit in habits if habit.streak.current_streak > 0)
        
        overdue_tasks = Task.objects.filter(
            user=user,
            due_date__lt=timezone.now(),
            status__in=['not_started', 'in_progress']
        ).count()
        
        priority_tasks = Task.objects.filter(
            user=user,
            priority__in=['critical', 'high'],
            status__in=['not_started', 'in_progress']
        ).order_by('-priority', 'due_date')[:5]
        
        from apps.tasks.serializers import TaskSerializer
        
        stats = {
            'today': {
                'tasks_completed': tasks_completed_today,
                'tasks_total': tasks_total_today,
                'pomodoros_completed': pomodoros_today,
                'habits_completed': habits_completed_today,
                'habits_total': habits.count(),
            },
            'week': {
                'tasks_completed': tasks_completed_week,
                'focus_time_minutes': total_focus_time_week,
                'pomodoros_completed': pomodoros_week.filter(is_completed=True).count(),
                'pomodoros_total': pomodoros_week.count(),
            },
            'habits': {
                'active_streaks': active_streaks,
                'total_habits': habits.count(),
            },
            'alerts': {
                'overdue_tasks': overdue_tasks,
            },
            'priority_tasks': TaskSerializer(priority_tasks, many=True).data,
        }
        
        return Response(stats)


class AnalyticsView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user = request.user
        period = request.query_params.get('period', 'week')
        
        today = timezone.now().date()
        
        if period == 'week':
            start_date = today - timedelta(days=7)
        elif period == 'month':
            start_date = today - timedelta(days=30)
        elif period == 'year':
            start_date = today - timedelta(days=365)
        else:
            start_date = today - timedelta(days=7)
        
        tasks = Task.objects.filter(user=user, created_at__date__gte=start_date)
        completed_tasks = tasks.filter(status='completed')
        
        pomodoros = PomodoroSession.objects.filter(
            user=user,
            started_at__date__gte=start_date
        )
        
        habits = Habit.objects.filter(user=user, is_active=True)
        habit_completions = HabitCompletion.objects.filter(
            habit__user=user,
            date__gte=start_date,
            skipped=False
        )
        
        analytics = {
            'tasks': {
                'created': tasks.count(),
                'completed': completed_tasks.count(),
                'completion_rate': (completed_tasks.count() / tasks.count() * 100) if tasks.count() > 0 else 0,
                'by_category': list(tasks.values('category').annotate(count=Count('id'))),
                'by_priority': list(tasks.values('priority').annotate(count=Count('id'))),
                'average_duration': completed_tasks.aggregate(avg=Avg('actual_duration'))['avg'] or 0,
            },
            'pomodoro': {
                'total_sessions': pomodoros.count(),
                'completed_sessions': pomodoros.filter(is_completed=True).count(),
                'total_focus_time': pomodoros.aggregate(total=Sum('actual_duration'))['total'] or 0,
                'average_focus_quality': pomodoros.filter(
                    focus_quality__isnull=False
                ).aggregate(avg=Avg('focus_quality'))['avg'] or 0,
                'total_distractions': pomodoros.aggregate(total=Sum('distraction_count'))['total'] or 0,
            },
            'habits': {
                'total_habits': habits.count(),
                'total_completions': habit_completions.count(),
                'average_success_rate': sum(h.streak.success_rate for h in habits) / habits.count() if habits.count() > 0 else 0,
                'longest_streaks': [
                    {'habit': h.name, 'streak': h.streak.longest_streak}
                    for h in habits.order_by('-streak__longest_streak')[:5]
                ],
            },
            'period': period,
            'start_date': start_date,
            'end_date': today,
        }
        
        return Response(analytics)
