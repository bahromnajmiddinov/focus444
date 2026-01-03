from django.contrib import admin
from .models import DailyNote, Note

@admin.register(DailyNote)
class DailyNoteAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'mood', 'energy_level', 'created_at']
    list_filter = ['date', 'mood']
    search_fields = ['user__username', 'morning_intention', 'evening_reflection']
    raw_id_fields = ['user']

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'is_pinned', 'is_archived', 'created_at']
    list_filter = ['is_pinned', 'is_archived', 'created_at']
    search_fields = ['title', 'content', 'tags']
    raw_id_fields = ['user']
