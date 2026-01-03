from rest_framework import serializers
from .models import User, UserPreferences

class UserPreferencesSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPreferences
        exclude = ['id', 'user']


class UserSerializer(serializers.ModelSerializer):
    preferences = UserPreferencesSerializer(read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name',
            'timezone', 'pomodoro_work_duration', 'pomodoro_short_break',
            'pomodoro_long_break', 'pomodoro_sessions_until_long_break',
            'theme', 'enable_sounds', 'enable_notifications',
            'energy_peak_time', 'preferences', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'first_name', 'last_name', 'timezone',
            'pomodoro_work_duration', 'pomodoro_short_break',
            'pomodoro_long_break', 'pomodoro_sessions_until_long_break',
            'theme', 'enable_sounds', 'enable_notifications',
            'energy_peak_time'
        ]
