from django import forms
from .models import Anime

class AnimeForm(forms.ModelForm):
    class Meta:
        model = Anime
        fields = ['title', 'genre', 'season', 'studio', 'age_rating', 'is_available']