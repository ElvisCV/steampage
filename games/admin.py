from django.contrib import admin
from .models import Game, Developer, Category

@admin.register(Developer)
class DeveloperAdmin(admin.ModelAdmin):
    list_display = ('name', 'website', 'created', 'updated')
    search_fields = ('name', 'description')
    list_filter = ('created', 'updated')
    readonly_fields = ('created', 'updated')
    
    fieldsets = (
        ('Información del Desarrollador', {
            'fields': ('name', 'description', 'website', 'logo')
        }),
        ('Metadatos', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'created', 'updated')
    search_fields = ('name', 'description')
    list_filter = ('created', 'updated')
    readonly_fields = ('created', 'updated')
    
    fieldsets = (
        ('Información de la Categoría', {
            'fields': ('name', 'description', 'icon')
        }),
        ('Metadatos', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('name', 'developer', 'category', 'price', 'release_date', 'created', 'updated')
    search_fields = ('name', 'description', 'developer__name', 'category__name', 'publisher')
    list_filter = ('created', 'updated', 'category', 'developer', 'release_date', 'price')
    readonly_fields = ('created', 'updated')
    
    fieldsets = (
        ('Información del Juego', {
            'fields': ('name', 'description', 'img', 'category'),
            'description': 'Sube una imagen del juego. La imagen se guardará en la carpeta media/games/'
        }),
        ('Información de Steam', {
            'fields': ('price', 'developer', 'publisher', 'release_date', 'steam_url')
        }),
        ('Metadatos', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        }),
    )