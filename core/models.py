from django.db import models

# from django.conf import settings
from django.contrib.auth import get_user_model

# desabilitei para usar o AUTH_USER .. de custom usuario do app USUAROS

'''
class Post(models.Model):
    autor = models.ForeignKey(get_user_model(), verbose_name='Autor', on_delete=models.CASCADE)
    titulo = models.CharField(verbose_name='Título', max_length=100)
    texto = models.TextField(verbose_name='Texto', max_length=1000)
    created_at = models.DateTimeField(verbose_name='Criado em', auto_now_add=True)

    def __str__(self):
        return self.titulo


'''
