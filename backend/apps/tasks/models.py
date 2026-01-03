from django.db import models
from django.conf import settings

class Task(models.Model):
    CATEGORY_CHOICES = [
        ('personal', 'Personal'),
        ('work', 'Work'),
        ('health', 'Health'),
        ('learning', 'Learning'),
        ('creative', 'Creative'),
        ('administrative', 'Administrative'),
    ]
    
    PRIORITY_CHOICES = [
        ('critical', 'Critical'),
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
        ('someday', 'Someday/Maybe'),
    ]
    
    STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('in_progress', 'In Progress'),
        ('blocked', 'Blocked'),
        ('completed', 'Completed'),
        ('abandoned', 'Abandoned'),
    ]
    
    ENERGY_CHOICES = [
        ('low', 'Low Energy'),
        ('medium', 'Medium Energy'),
        ('high', 'High Energy'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tasks')
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='subtasks')
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='personal')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    
    estimated_duration = models.IntegerField(null=True, blank=True, help_text='Estimated duration in minutes')
    actual_duration = models.IntegerField(null=True, blank=True, help_text='Actual duration in minutes')
    energy_level = models.CharField(max_length=10, choices=ENERGY_CHOICES, null=True, blank=True)
    
    due_date = models.DateTimeField(null=True, blank=True)
    reminder_time = models.DateTimeField(null=True, blank=True)
    
    tags = models.CharField(max_length=255, blank=True, help_text='Comma-separated tags')
    
    is_recurring = models.BooleanField(default=False)
    recurrence_pattern = models.CharField(max_length=50, blank=True)
    
    order = models.IntegerField(default=0)
    
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'tasks'
        ordering = ['-priority', 'order', '-created_at']
    
    def __str__(self):
        return self.title
    
    @property
    def is_overdue(self):
        if self.due_date and self.status not in ['completed', 'abandoned']:
            from django.utils import timezone
            return timezone.now() > self.due_date
        return False


class TaskDependency(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='dependencies')
    depends_on = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='dependent_tasks')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'task_dependencies'
        unique_together = ['task', 'depends_on']
    
    def __str__(self):
        return f"{self.task.title} depends on {self.depends_on.title}"
