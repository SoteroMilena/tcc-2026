from django.db import models

# Create your models here.
# prestador/models.py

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
