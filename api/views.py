from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from games.models import Game

@csrf_exempt
@require_http_methods(["GET", "POST"])
def game_api(request):
    if request.method == 'GET':
        games = Game.objects.select_related('developer', 'category').all()
        games_data = []
        
        for game in games:
            games_data.append({
                'id': game.id,
                'name': game.name,
                'description': game.description,
                'price': float(game.price) if game.price else None,
                'developer': game.developer.name if game.developer else None,
                'category': game.category.name if game.category else None,
                'publisher': game.publisher,
                'release_date': game.release_date.isoformat() if game.release_date else None,
                'steam_url': game.steam_url,
                'created': game.created.isoformat(),
                'updated': game.updated.isoformat(),
            })
        
        return JsonResponse({
            'status': 'success',
            'count': len(games_data),
            'games': games_data
        }, safe=False)
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            required_fields = ['name', 'description']
            for field in required_fields:
                if field not in data:
                    return JsonResponse({
                        'status': 'error',
                        'message': f'Campo requerido faltante: {field}'
                    }, status=400)
            
            game = Game.objects.create(
                name=data['name'],
                description=data['description'],
                price=data.get('price'),
                publisher=data.get('publisher'),
                release_date=data.get('release_date'),
                steam_url=data.get('steam_url'),
            )
            if data.get('developer'):
                from games.models import Developer
                try:
                    developer = Developer.objects.get(name=data['developer'])
                    game.developer = developer
                except Developer.DoesNotExist:
                    pass
            
            if data.get('category'):
                from games.models import Category
                try:
                    category = Category.objects.get(name=data['category'])
                    game.category = category
                except Category.DoesNotExist:
                    pass
            
            game.save()
            
            return JsonResponse({
                'status': 'success',
                'message': 'Juego creado exitosamente',
                'game': {
                    'id': game.id,
                    'name': game.name,
                    'description': game.description,
                    'price': float(game.price) if game.price else None,
                    'developer': game.developer.name if game.developer else None,
                    'category': game.category.name if game.category else None,
                }
            }, status=201)
        
        except json.JSONDecodeError:
            return JsonResponse({
                'status': 'error',
                'message': 'JSON inválido'
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            }, status=500)
