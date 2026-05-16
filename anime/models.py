from django.db import models
from django.contrib.auth.models import User

class Anime(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название')
    genre = models.CharField(max_length=100, verbose_name='Жанр')
    season = models.CharField(max_length=50, verbose_name='Сезон (год)')
    studio = models.CharField(max_length=200, verbose_name='Студия')
    age_rating = models.CharField(max_length=20, verbose_name='Возрастной рейтинг')
    is_available = models.BooleanField(default=True, verbose_name='Доступно онлайн')
    added_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Добавил пользователь')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
