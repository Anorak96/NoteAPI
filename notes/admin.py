from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'created', 'updated')
    search_fields = ('title', 'body')
    list_filter = ('created', 'updated')
    ordering = ('-created',)
    date_hierarchy = 'created'