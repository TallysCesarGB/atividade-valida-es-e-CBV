from django import forms
import django.forms as forms
from .models import Post, Autor


class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = '__all__'

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'
    
    def clean_titulo(self):
        """Validação específica do título"""
        titulo = self.cleaned_data.get('titulo', '')
        palavras = titulo.split()
        
        if len(palavras) < 3:
            raise forms.ValidationError('O título deve conter pelo menos 3 palavras.')
        
        return titulo
    
    def clean(self):
        cleaned_data = super().clean()
        
        if 'titulo' in self.errors:
            return cleaned_data
        
        status = cleaned_data.get('status')
        conteudo = cleaned_data.get('conteudo', '')
        
        if status == 'publicado' and len(conteudo) < 50:
            raise forms.ValidationError({
                'conteudo': 'O conteúdo deve conter pelo menos 50 caracteres para ser publicado.'
            })
        
        return cleaned_data