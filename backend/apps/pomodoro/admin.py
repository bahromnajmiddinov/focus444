from django.contrib import admin
from .models import PomodoroSession, Distraction, PomodoroStreak

@admin.register(PomodoroSession)
class PomodoroSessionAdmin(admin.ModelAdmin):
    list_display = ['user', 'session_type', 'planned_duration', 'actual_duration', 'is_completed', 'started_at']
    list_filter = ['session_type', 'is_completed', 'started_at']
    search_fields = ['user__username', 'notes']
    raw_id_fields = ['user', 'task']

@admin.register(Distraction)
class DistractionAdmin(admin.ModelAdmin):
    list_display = ['session', 'content', 'created_at']
    list_filter = ['created_at']
    raw_id_fields = ['session']

@admin.register(PomodoroStreak)
class PomodoroStreakAdmin(admin.ModelAdmin):
    list_display = ['user', 'current_streak', 'longest_streak', 'total_sessions', 'last_session_date']
    list_filter = ['last_session_date']
    search_fields = ['user__username']
