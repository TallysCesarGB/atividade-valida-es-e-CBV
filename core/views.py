from django.shortcuts import render, redirect
from django.db.models import Q
from django.urls import reverse_lazy
from core.forms import AutorForm
from .models import Autor, Post
from .forms import PostForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib import messages
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    )

# Create your views here.
def autor(request):
    return render(request, 'core/autor.html')

def post(request):
    return render(request, 'core/post.html')


class PostListView(ListView):
    model = Post
    template_name = 'core/index.html'
    context_object_name = 'posts'
    queryset = Post.objects.filter(status='publicado').order_by('-data_publicacao')
    paginate_by = 5

class PostDetailView(DetailView):
    model = Post
    template_name = 'core/detalhe_post.html'
    context_object_name = 'post'

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'core/form_post.html'
    success_url = reverse_lazy('index')
    
    def form_valid(self, form):
        reponse = super().form_valid(form)
        messages.success(self.request, 'Post criado com sucesso!')
        return reponse
    
class PostUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'core/form_post.html'
    success_url = reverse_lazy('index')
    permission_required = 'core.change_post'
    
class PostDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Post
    template_name = 'core/confirme_delete.html'
    success_url = reverse_lazy('index')
    permission_required = 'core.delete_post'
    

class RegistroView(CreateView):
    form_class = UserCreationForm
    template_name = 'core/logup.html'
    success_url = reverse_lazy('login')

def search(request):
    query = request.GET.get('q', '')
    
    posts = (
        Post.objects
        .filter(status='publicado')
        .filter(
            Q(titulo__icontains=query) |
            Q(conteudo__icontains=query) |
            Q(categoria__nome__icontains=query) |
            Q(autor__nome__icontains=query)
        )
        .order_by('-data_publicacao')
    )
    
    return render(
        request,
        'core/search.html',
        {
            'posts': posts,
            'query': query,
        }
    )

def cria_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = AutorForm()
    return render(request, 'core/form_autor.html', {'form': form})