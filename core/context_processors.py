def steam_context(request):
    try:
        from games.models import Category, Developer
        return {
            'all_categories': Category.objects.all().order_by('name'),
            'total_games': Category.objects.count() if Category.objects.exists() else 0,
            'featured_developers': Developer.objects.all()[:5],
        }
    except Exception:
        return {
            'all_categories': [],
            'total_games': 0,
            'featured_developers': [],
        }

