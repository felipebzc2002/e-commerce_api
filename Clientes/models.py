from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Cliente(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    nome = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    cep = models.CharField(max_length=8)
    logradouro = models.CharField(max_length=50, blank=True, null=True)
    bairro = models.CharField(max_length=30, blank=True, null=True) 
    cidade = models.CharField(max_length=30, blank=True, null=True)
    uf = models.CharField(max_length=2, blank=True, null=True)


    def __str__(self):
        return self.nome
    