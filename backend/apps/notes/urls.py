from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DailyNoteViewSet, NoteViewSet

router = DefaultRouter()
router.register(r'daily', DailyNoteViewSet, basename='daily-note')
router.register(r'', NoteViewSet, basename='note')

urlpatterns = [
    path('', include(router.urls)),
]
