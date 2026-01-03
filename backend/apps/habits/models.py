from django.db import models
from django.conf import settings
from datetime import timedelta

class Habit(models.Model):
    FREQUENCY_CHOICES = [
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
        ('custom', 'Custom'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='habits')
    
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=50, blank=True)
    icon = models.CharField(max_length=50, blank=True)
    color = models.CharField(max_length=7, default='#3B82F6')
    
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES, default='daily')
    target_days = models.CharField(max_length=50, blank=True, help_text='Comma-separated days for weekly habits')
    target_count = models.IntegerField(default=1, help_text='Target count per period')
    
    reminder_time = models.TimeField(null=True, blank=True)
    reminder_enabled = models.BooleanField(default=True)
    
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'habits'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class HabitCompletion(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name='completions')
    completed_at = models.DateTimeField(auto_now_add=True)
    date = models.DateField()
    notes = models.TextField(blank=True)
    skipped = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'habit_completions'
        ordering = ['-date']
        unique_together = ['habit', 'date']
    
    def __str__(self):
        status = 'Skipped' if self.skipped else 'Completed'
        return f"{self.habit.name} - {status} on {self.date}"


class HabitStreak(models.Model):
    habit = models.OneToOneField(Habit, on_delete=models.CASCADE, related_name='streak')
    
    current_streak = models.IntegerField(default=0)
    longest_streak = models.IntegerField(default=0)
    
    freeze_days_available = models.IntegerField(default=2)
    freeze_days_used = models.IntegerField(default=0)
    
    last_completed_date = models.DateField(null=True, blank=True)
    
    total_completions = models.IntegerField(default=0)
    success_rate = models.FloatField(default=0.0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'habit_streaks'
    
    def __str__(self):
        return f"{self.habit.name} - Streak: {self.current_streak}"
    
    def update_streak(self, completion_date):
        from django.utils import timezone
        
        if not self.last_completed_date:
            self.current_streak = 1
        elif self.last_completed_date == completion_date - timedelta(days=1):
            self.current_streak += 1
        elif self.last_completed_date < completion_date - timedelta(days=1):
            days_missed = (completion_date - self.last_completed_date).days - 1
            if self.freeze_days_available >= days_missed:
                self.freeze_days_used += days_missed
                self.freeze_days_available -= days_missed
            else:
                self.current_streak = 1
                self.freeze_days_used = 0
                self.freeze_days_available = 2
        
        if self.current_streak > self.longest_streak:
            self.longest_streak = self.current_streak
        
        self.last_completed_date = completion_date
        self.total_completions += 1
        self.save()
