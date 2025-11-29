from django.db import models

class Developer(models.Model):
    name = models.CharField(max_length=200, unique=True, verbose_name="Nombre del Desarrollador")
    description = models.TextField(blank=True, null=True, verbose_name="Descripción")
    website = models.URLField(max_length=500, blank=True, null=True, verbose_name="Sitio Web")
    logo = models.ImageField(upload_to='developers/', blank=True, null=True, verbose_name="Logo")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")
    
    class Meta:
        verbose_name = "Desarrollador"
        verbose_name_plural = "Desarrolladores"
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Nombre de la Categoría")
    description = models.TextField(blank=True, null=True, verbose_name="Descripción")
    icon = models.CharField(max_length=50, blank=True, null=True, verbose_name="Icono (Font Awesome)")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")
    
    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Game(models.Model):
    # Campos principales
    name = models.CharField(max_length=200, verbose_name="Nombre del Juego")
    description = models.TextField(verbose_name="Descripción")
    img = models.ImageField(upload_to='games/', null=True, blank=True, verbose_name="Imagen del Juego")
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Precio (USD)")
    # Relaciones con ForeignKey
    developer = models.ForeignKey(Developer, on_delete=models.SET_NULL, null=True, blank=True, related_name='games', verbose_name="Desarrollador")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='games', verbose_name="Categoría")
    publisher = models.CharField(max_length=200, null=True, blank=True, verbose_name="Editor")
    release_date = models.DateField(null=True, blank=True, verbose_name="Fecha de Lanzamiento")
    steam_url = models.URLField(max_length=500, null=True, blank=True, verbose_name="URL de Steam")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")
    
    class Meta:
        verbose_name = "Juego"
        verbose_name_plural = "Juegos"
        ordering = ['-created']
    
    def __str__(self):
        return self.name