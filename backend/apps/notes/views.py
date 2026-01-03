from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import DailyNote, Note
from .serializers import DailyNoteSerializer, NoteSerializer

class DailyNoteViewSet(viewsets.ModelViewSet):
    serializer_class = DailyNoteSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return DailyNote.objects.filter(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def today(self, request):
        today = timezone.now().date()
        note, created = DailyNote.objects.get_or_create(
            user=request.user,
            date=today
        )
        serializer = self.get_serializer(note)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_date(self, request):
        date_str = request.query_params.get('date')
        if not date_str:
            return Response(
                {'error': 'Date parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            date = timezone.datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            return Response(
                {'error': 'Invalid date format. Use YYYY-MM-DD'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        note, created = DailyNote.objects.get_or_create(
            user=request.user,
            date=date
        )
        serializer = self.get_serializer(note)
        return Response(serializer.data)


class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Note.objects.filter(user=self.request.user, is_archived=False)
        return queryset
    
    @action(detail=True, methods=['post'])
    def pin(self, request, pk=None):
        note = self.get_object()
        note.is_pinned = not note.is_pinned
        note.save()
        return Response(self.get_serializer(note).data)
    
    @action(detail=True, methods=['post'])
    def archive(self, request, pk=None):
        note = self.get_object()
        note.is_archived = True
        note.save()
        return Response(self.get_serializer(note).data)
    
    @action(detail=False, methods=['get'])
    def archived(self, request):
        notes = Note.objects.filter(user=request.user, is_archived=True)
        serializer = self.get_serializer(notes, many=True)
        return Response(serializer.data)
