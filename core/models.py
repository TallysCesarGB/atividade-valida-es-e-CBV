from django.db import models

class Autor(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    biografia = models.TextField(blank=True)
    
    def __str__(self):
        return self.nome
    
class Post(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    data_publicacao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[('rascunho', 'Rascunho'), ('publicado', 'Publicado')], default='rascunho')
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name='posts')
    categoria = models.ManyToManyField('Categoria', related_name='posts')
    
    def __str__(self):
        return self.titulo
    
class PerfilAutor(models.Model):
    site_pessoal = models.URLField(blank=True)
    rede_social = models.TextField(blank=True)
    autor = models.OneToOneField(Autor, on_delete=models.CASCADE, related_name='perfil')
    
    def __str__(self):
        return f'Perfil de {self.autor.nome}'
    
class Categoria(models.Model):
    nome = models.CharField(max_length=50)
    descricao = models.TextField(blank=True)
    
    def __str__(self):
        return self.nome