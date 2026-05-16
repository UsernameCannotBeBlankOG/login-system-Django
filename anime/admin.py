from django.contrib import admin
from .models import Anime

@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'studio', 'is_available', 'added_by')
    list_filter = ('genre', 'is_available')
