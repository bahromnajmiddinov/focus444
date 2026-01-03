from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import Habit, HabitCompletion, HabitStreak
from .serializers import HabitSerializer, HabitDetailSerializer, HabitCompletionSerializer

class HabitViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user, is_active=True)
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return HabitDetailSerializer
        return HabitSerializer
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        habit = self.get_object()
        today = timezone.now().date()
        
        completion, created = HabitCompletion.objects.get_or_create(
            habit=habit,
            date=today,
            defaults={'notes': request.data.get('notes', '')}
        )
        
        if not created and completion.skipped:
            completion.skipped = False
            completion.notes = request.data.get('notes', '')
            completion.save()
        
        streak = habit.streak
        streak.update_streak(today)
        
        return Response(HabitSerializer(habit).data)
    
    @action(detail=True, methods=['post'])
    def skip(self, request, pk=None):
        habit = self.get_object()
        today = timezone.now().date()
        
        completion, created = HabitCompletion.objects.get_or_create(
            habit=habit,
            date=today,
            defaults={
                'skipped': True,
                'notes': request.data.get('notes', '')
            }
        )
        
        if not created:
            completion.skipped = True
            completion.notes = request.data.get('notes', '')
            completion.save()
        
        return Response(HabitSerializer(habit).data)
    
    @action(detail=False, methods=['get'])
    def today(self, request):
        habits = self.get_queryset()
        serializer = self.get_serializer(habits, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        habits = self.get_queryset()
        
        stats = {
            'total_habits': habits.count(),
            'active_streaks': sum(1 for h in habits if h.streak.current_streak > 0),
            'completed_today': sum(1 for h in habits if self.get_serializer(h).data['completed_today']),
            'total_completions': sum(h.streak.total_completions for h in habits),
            'average_success_rate': sum(h.streak.success_rate for h in habits) / habits.count() if habits.count() > 0 else 0,
        }
        
        return Response(stats)
