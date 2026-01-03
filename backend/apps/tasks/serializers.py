from rest_framework import serializers
from .models import Task, TaskDependency

class TaskSerializer(serializers.ModelSerializer):
    is_overdue = serializers.ReadOnlyField()
    subtasks_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'category', 'priority', 'status',
            'estimated_duration', 'actual_duration', 'energy_level',
            'due_date', 'reminder_time', 'tags', 'is_recurring',
            'recurrence_pattern', 'parent', 'order', 'is_overdue',
            'subtasks_count', 'completed_at', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'actual_duration', 'completed_at']
    
    def get_subtasks_count(self, obj):
        return obj.subtasks.count()
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class TaskDetailSerializer(TaskSerializer):
    subtasks = serializers.SerializerMethodField()
    dependencies = serializers.SerializerMethodField()
    
    class Meta(TaskSerializer.Meta):
        fields = TaskSerializer.Meta.fields + ['subtasks', 'dependencies']
    
    def get_subtasks(self, obj):
        subtasks = obj.subtasks.all()
        return TaskSerializer(subtasks, many=True).data
    
    def get_dependencies(self, obj):
        deps = obj.dependencies.all()
        return [{'id': d.depends_on.id, 'title': d.depends_on.title} for d in deps]


class TaskQuickCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['title', 'category', 'priority']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
