from django.urls import path
from . import views

app_name = 'api_consumer'

urlpatterns = [
    path('', views.api_games_view, name='api_games'),
]

