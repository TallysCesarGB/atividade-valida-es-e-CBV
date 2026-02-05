
from django.contrib import admin
from django.urls import path
from . import views
from .views import (
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    )

urlpatterns = [
    path('', PostListView.as_view(), name='index'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='detalhe_post'),
    path('search/', views.search, name='search'),
    path('autores/novo/', views.cria_autor, name='cria_autor'),
    path('posts/novo/', PostCreateView.as_view(), name='cria_post'),
    
    path('post/<int:pk>/editar/', PostUpdateView.as_view(), name='editar_post'),
    path('post/<int:pk>/apagar/', PostDeleteView.as_view(), name='apagar_post'),
]