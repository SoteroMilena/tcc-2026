
from django.db import models

class UsuarioPrestador(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    data_nasc = models.DateField()
    senha = models.CharField(max_length=128)
    cidade = models.CharField(max_length=100)
    rua = models.CharField(max_length=100)
    num_casa = models.CharField(max_length=10)
    bairro = models.CharField(max_length=100)

    def __str__(self):
        return self.nome
    
class UsuarioContratante(models.Model):
    # Adicione os campos que você precisa para um contratante
    # Por exemplo:
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=128)
    # ... adicione outros campos se precisar (cidade, etc)

    def __str__(self):
        return self.nome