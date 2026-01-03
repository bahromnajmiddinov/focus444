import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

app = Celery('adhd_productivity')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'send-habit-reminders': {
        'task': 'apps.habits.tasks.send_habit_reminders',
        'schedule': crontab(minute='*/30'),
    },
    'check-streak-risks': {
        'task': 'apps.habits.tasks.check_streak_risks',
        'schedule': crontab(hour='20', minute='0'),
    },
    'send-daily-planning-prompt': {
        'task': 'apps.analytics.tasks.send_daily_planning_prompt',
        'schedule': crontab(hour='8', minute='0'),
    },
    'send-evening-review-prompt': {
        'task': 'apps.analytics.tasks.send_evening_review_prompt',
        'schedule': crontab(hour='20', minute='0'),
    },
}
