from rest_framework import serializers
from .models import PomodoroSession, Distraction, PomodoroStreak

class DistractionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Distraction
        fields = ['id', 'content', 'created_at']
        read_only_fields = ['id', 'created_at']


class PomodoroSessionSerializer(serializers.ModelSerializer):
    distractions = DistractionSerializer(many=True, read_only=True)
    task_title = serializers.CharField(source='task.title', read_only=True)
    
    class Meta:
        model = PomodoroSession
        fields = [
            'id', 'task', 'task_title', 'session_type', 'planned_duration',
            'actual_duration', 'is_completed', 'stop_reason', 'focus_quality',
            'distraction_count', 'notes', 'distractions', 'started_at', 'ended_at'
        ]
        read_only_fields = ['id', 'started_at', 'distraction_count']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class PomodoroStreakSerializer(serializers.ModelSerializer):
    class Meta:
        model = PomodoroStreak
        fields = [
            'current_streak', 'longest_streak', 'last_session_date',
            'total_sessions', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
