from rest_framework import serializers
from .models import Habit, HabitCompletion, HabitStreak

class HabitStreakSerializer(serializers.ModelSerializer):
    class Meta:
        model = HabitStreak
        fields = [
            'current_streak', 'longest_streak', 'freeze_days_available',
            'freeze_days_used', 'last_completed_date', 'total_completions',
            'success_rate'
        ]


class HabitCompletionSerializer(serializers.ModelSerializer):
    class Meta:
        model = HabitCompletion
        fields = ['id', 'date', 'notes', 'skipped', 'completed_at']
        read_only_fields = ['id', 'completed_at']


class HabitSerializer(serializers.ModelSerializer):
    streak = HabitStreakSerializer(read_only=True)
    completed_today = serializers.SerializerMethodField()
    
    class Meta:
        model = Habit
        fields = [
            'id', 'name', 'description', 'category', 'icon', 'color',
            'frequency', 'target_days', 'target_count', 'reminder_time',
            'reminder_enabled', 'is_active', 'streak', 'completed_today',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_completed_today(self, obj):
        from django.utils import timezone
        today = timezone.now().date()
        return obj.completions.filter(date=today, skipped=False).exists()
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        habit = super().create(validated_data)
        HabitStreak.objects.create(habit=habit)
        return habit


class HabitDetailSerializer(HabitSerializer):
    recent_completions = serializers.SerializerMethodField()
    
    class Meta(HabitSerializer.Meta):
        fields = HabitSerializer.Meta.fields + ['recent_completions']
    
    def get_recent_completions(self, obj):
        from django.utils import timezone
        thirty_days_ago = timezone.now().date() - timezone.timedelta(days=30)
        completions = obj.completions.filter(date__gte=thirty_days_ago)
        return HabitCompletionSerializer(completions, many=True).data
