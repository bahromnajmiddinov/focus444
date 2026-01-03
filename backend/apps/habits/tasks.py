from celery import shared_task
from django.utils import timezone

@shared_task
def send_habit_reminders():
    from .models import Habit
    
    now = timezone.now()
    current_time = now.time()
    
    habits = Habit.objects.filter(
        is_active=True,
        reminder_enabled=True,
        reminder_time__isnull=False
    )
    
    for habit in habits:
        if habit.reminder_time.hour == current_time.hour:
            print(f"Sending reminder for habit: {habit.name} to user: {habit.user.username}")

@shared_task
def check_streak_risks():
    from .models import Habit, HabitCompletion
    
    today = timezone.now().date()
    
    habits = Habit.objects.filter(is_active=True, frequency='daily')
    
    for habit in habits:
        completion_today = HabitCompletion.objects.filter(
            habit=habit,
            date=today
        ).exists()
        
        if not completion_today:
            print(f"Streak at risk for habit: {habit.name} - user: {habit.user.username}")
