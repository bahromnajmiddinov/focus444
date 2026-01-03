from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from datetime import timedelta
from .models import PomodoroSession, Distraction, PomodoroStreak
from .serializers import PomodoroSessionSerializer, DistractionSerializer, PomodoroStreakSerializer

class PomodoroSessionViewSet(viewsets.ModelViewSet):
    serializer_class = PomodoroSessionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return PomodoroSession.objects.filter(user=self.request.user)
    
    @action(detail=True, methods=['post'])
    def end(self, request, pk=None):
        session = self.get_object()
        if session.ended_at:
            return Response(
                {'error': 'Session already ended'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        session.ended_at = timezone.now()
        duration = (session.ended_at - session.started_at).total_seconds() / 60
        session.actual_duration = int(duration)
        
        if 'is_completed' in request.data:
            session.is_completed = request.data['is_completed']
        if 'stop_reason' in request.data:
            session.stop_reason = request.data['stop_reason']
        if 'focus_quality' in request.data:
            session.focus_quality = request.data['focus_quality']
        if 'notes' in request.data:
            session.notes = request.data['notes']
        
        session.save()
        
        if session.is_completed and session.session_type == 'work':
            self._update_streak(request.user)
        
        return Response(self.get_serializer(session).data)
    
    @action(detail=True, methods=['post'])
    def add_distraction(self, request, pk=None):
        session = self.get_object()
        content = request.data.get('content', '')
        
        distraction = Distraction.objects.create(
            session=session,
            content=content
        )
        session.distraction_count += 1
        session.save()
        
        return Response(DistractionSerializer(distraction).data)
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        active_session = self.get_queryset().filter(ended_at__isnull=True).first()
        if active_session:
            return Response(self.get_serializer(active_session).data)
        return Response(None)
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        today = timezone.now().date()
        week_ago = today - timedelta(days=7)
        
        sessions = self.get_queryset().filter(started_at__date__gte=week_ago)
        
        stats = {
            'total_sessions': sessions.count(),
            'completed_sessions': sessions.filter(is_completed=True).count(),
            'total_focus_time': sum(s.actual_duration or 0 for s in sessions),
            'today_sessions': sessions.filter(started_at__date=today).count(),
            'average_focus_quality': sessions.filter(
                focus_quality__isnull=False
            ).aggregate(avg=models.Avg('focus_quality'))['avg'] or 0,
        }
        
        return Response(stats)
    
    @action(detail=False, methods=['get'])
    def streak(self, request):
        streak, created = PomodoroStreak.objects.get_or_create(user=request.user)
        return Response(PomodoroStreakSerializer(streak).data)
    
    def _update_streak(self, user):
        from django.db import models
        
        streak, created = PomodoroStreak.objects.get_or_create(user=user)
        today = timezone.now().date()
        
        if streak.last_session_date == today:
            return
        
        if streak.last_session_date == today - timedelta(days=1):
            streak.current_streak += 1
        elif not created:
            streak.current_streak = 1
        else:
            streak.current_streak = 1
        
        if streak.current_streak > streak.longest_streak:
            streak.longest_streak = streak.current_streak
        
        streak.last_session_date = today
        streak.total_sessions += 1
        streak.save()
