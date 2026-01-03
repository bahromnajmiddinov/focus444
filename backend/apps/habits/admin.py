from django.contrib import admin
from .models import Habit, HabitCompletion, HabitStreak

@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'frequency', 'is_active', 'created_at']
    list_filter = ['frequency', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    raw_id_fields = ['user']

@admin.register(HabitCompletion)
class HabitCompletionAdmin(admin.ModelAdmin):
    list_display = ['habit', 'date', 'skipped', 'completed_at']
    list_filter = ['skipped', 'date']
    raw_id_fields = ['habit']

@admin.register(HabitStreak)
class HabitStreakAdmin(admin.ModelAdmin):
    list_display = ['habit', 'current_streak', 'longest_streak', 'total_completions', 'success_rate']
    raw_id_fields = ['habit']
