from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)
    timezone = models.CharField(max_length=50, default='UTC')
    
    pomodoro_work_duration = models.IntegerField(default=25)
    pomodoro_short_break = models.IntegerField(default=5)
    pomodoro_long_break = models.IntegerField(default=15)
    pomodoro_sessions_until_long_break = models.IntegerField(default=4)
    
    theme = models.CharField(max_length=20, default='light')
    enable_sounds = models.BooleanField(default=True)
    enable_notifications = models.BooleanField(default=True)
    
    energy_peak_time = models.CharField(max_length=20, default='morning')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
    
    def __str__(self):
        return self.username


class UserPreferences(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='preferences')
    
    daily_planning_reminder = models.TimeField(null=True, blank=True)
    evening_review_reminder = models.TimeField(null=True, blank=True)
    
    focus_mode_enabled = models.BooleanField(default=False)
    reduce_motion = models.BooleanField(default=False)
    high_contrast = models.BooleanField(default=False)
    
    quote_of_day_enabled = models.BooleanField(default=True)
    celebration_animations = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_preferences'
    
    def __str__(self):
        return f"{self.user.username}'s preferences"
