from django.shortcuts import render
from django.conf import settings
import requests

def api_games_view(request):
    api_url = f'http://{request.get_host()}/api/games/'
    
    try:
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        games = data.get('games', [])
        count = data.get('count', 0)
        
        context = {
            'games': games,
            'count': count,
            'api_url': api_url,
            'error': None
        }
    except requests.exceptions.RequestException as e:
        context = {
            'games': [],
            'count': 0,
            'api_url': api_url,
            'error': f'Error al consumir la API: {str(e)}'
        }
    
    return render(request, 'api_consumer/games.html', context)
