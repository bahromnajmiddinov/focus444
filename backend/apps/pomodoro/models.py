from django.db import models
from django.conf import settings

class PomodoroSession(models.Model):
    SESSION_TYPE_CHOICES = [
        ('work', 'Work'),
        ('short_break', 'Short Break'),
        ('long_break', 'Long Break'),
    ]
    
    STOP_REASON_CHOICES = [
        ('completed', 'Completed'),
        ('distraction', 'Distraction'),
        ('task_complete', 'Task Complete'),
        ('break_needed', 'Break Needed'),
        ('interrupted', 'Interrupted'),
        ('other', 'Other'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='pomodoro_sessions')
    task = models.ForeignKey('tasks.Task', null=True, blank=True, on_delete=models.SET_NULL, related_name='pomodoro_sessions')
    
    session_type = models.CharField(max_length=20, choices=SESSION_TYPE_CHOICES, default='work')
    planned_duration = models.IntegerField(help_text='Planned duration in minutes')
    actual_duration = models.IntegerField(null=True, blank=True, help_text='Actual duration in minutes')
    
    is_completed = models.BooleanField(default=False)
    stop_reason = models.CharField(max_length=20, choices=STOP_REASON_CHOICES, null=True, blank=True)
    
    focus_quality = models.IntegerField(null=True, blank=True, help_text='Self-rated focus quality (1-10)')
    
    distraction_count = models.IntegerField(default=0)
    
    notes = models.TextField(blank=True)
    
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'pomodoro_sessions'
        ordering = ['-started_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.session_type} - {self.started_at}"


class Distraction(models.Model):
    session = models.ForeignKey(PomodoroSession, on_delete=models.CASCADE, related_name='distractions')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'distractions'
        ordering = ['created_at']
    
    def __str__(self):
        return f"Distraction in session {self.session.id}"


class PomodoroStreak(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='pomodoro_streak')
    current_streak = models.IntegerField(default=0)
    longest_streak = models.IntegerField(default=0)
    last_session_date = models.DateField(null=True, blank=True)
    total_sessions = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'pomodoro_streaks'
    
    def __str__(self):
        return f"{self.user.username} - Streak: {self.current_streak}"
