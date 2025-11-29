from django.views.generic import ListView
from .models import Game, Category

class GameListView(ListView):
    model = Game
    template_name = 'games/game_list.html'
    context_object_name = 'games'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = Game.objects.select_related('developer', 'category').all()
        
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category__id=category)
        
        price_min = self.request.GET.get('price_min')
        price_max = self.request.GET.get('price_max')
        if price_min:
            queryset = queryset.filter(price__gte=price_min)
        if price_max:
            queryset = queryset.filter(price__lte=price_max)
        
        return queryset.order_by('-created')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all().order_by('name')
        return context