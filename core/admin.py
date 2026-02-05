from django.contrib import admin
from .models import (
    Autor,
    Post,
    PerfilAutor,
    Categoria,
    )

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email')
    search_fields = ('nome',)
    
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'status', 'data_publicacao',)
    list_filter = ('status', 'data_publicacao', 'autor', 'categoria',)
    search_fields = ('titulo', 'conteudo', 'categoria__nome', 'autor__nome',)
    ordering = ('-data_publicacao',)

@admin.register(PerfilAutor)
class PerfilAutorAdmin(admin.ModelAdmin):
    list_display = ('autor', 'site_pessoal',)
    search_fields = ('autor__nome',)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'descricao')
    search_fields = ('nome', 'descricao')