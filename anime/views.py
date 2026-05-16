from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Anime
from .forms import AnimeForm
import re


def home(request):
    anime_list = Anime.objects.all().order_by('-created_at')
    return render(request, 'anime/home.html', {'anime_list': anime_list})


@login_required
def add_anime(request):
    if request.method == 'POST':
        form = AnimeForm(request.POST)
        if form.is_valid():
            anime = form.save(commit=False)
            anime.added_by = request.user
            anime.save()
            messages.success(request, 'Аниме добавлено!')
            return redirect('home')
    else:
        form = AnimeForm()
    return render(request, 'anime/add_anime.html', {'form': form})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            if not re.match(r'^[a-zA-Z0-9]{1,16}$', username):
                messages.error(request, 'Логин должен содержать только латинские буквы и цифры, не более 16 символов')
                return render(request, 'anime/register.html', {'form': form})

            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация успешна!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'anime/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if username and password:
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, 'Неверный логин или пароль')
        else:
            messages.error(request, 'Заполните оба поля')
    return render(request, 'anime/login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'Вы вышли из системы')
    return redirect('home')