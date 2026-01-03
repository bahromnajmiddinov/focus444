from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, UserPreferences

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Pomodoro Settings', {'fields': (
            'pomodoro_work_duration', 'pomodoro_short_break',
            'pomodoro_long_break', 'pomodoro_sessions_until_long_break'
        )}),
        ('Preferences', {'fields': ('theme', 'enable_sounds', 'enable_notifications', 'energy_peak_time', 'timezone')}),
    )

@admin.register(UserPreferences)
class UserPreferencesAdmin(admin.ModelAdmin):
    list_display = ['user', 'focus_mode_enabled', 'celebration_animations']
    list_filter = ['focus_mode_enabled', 'reduce_motion']
