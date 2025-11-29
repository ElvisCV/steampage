from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('games/', views.game_api, name='game_api'),
]

