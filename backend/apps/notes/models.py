from django.db import models
from django.conf import settings

class DailyNote(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='daily_notes')
    date = models.DateField()
    
    morning_intention = models.TextField(blank=True)
    evening_reflection = models.TextField(blank=True)
    gratitude = models.TextField(blank=True)
    wins = models.TextField(blank=True)
    challenges = models.TextField(blank=True)
    tomorrow_focus = models.TextField(blank=True)
    free_form = models.TextField(blank=True)
    
    mood = models.CharField(max_length=20, blank=True)
    energy_level = models.IntegerField(null=True, blank=True, help_text='Energy level 1-10')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'daily_notes'
        unique_together = ['user', 'date']
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.user.username} - {self.date}"


class Note(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notes')
    
    title = models.CharField(max_length=255)
    content = models.TextField()
    
    tags = models.CharField(max_length=255, blank=True)
    
    is_pinned = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'notes'
        ordering = ['-is_pinned', '-updated_at']
    
    def __str__(self):
        return self.title
