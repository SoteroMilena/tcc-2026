# servicos/models.py
from django.db import models

# 1. REMOVEMOS AS IMPORTAÇÕES problemáticas
# (Deixamos 'UsuarioContratante' removido também,
# pois já está como string lá embaixo)
# 
# from contratante.models import UsuarioContratante  <- REMOVIDO
# from contratante.models import UsuarioPrestador   <- REMOVIDO


class Servico(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    categoria = models.CharField(max_length=50)
    valor_medio = models.DecimalField(max_digits=8, decimal_places=2)
    
    # 2. APLICAMOS A MESMA LÓGICA DA STRING AQUI:
    prestador = models.ForeignKey(
        'contratante.UsuarioPrestador',  # <-- CORRIGIDO
        on_delete=models.CASCADE, 
        related_name='servicos'
    )

    def __str__(self):
        return self.titulo


class Contratacao(models.Model):
    servico = models.ForeignKey(Servico, on_delete=models.CASCADE)
    
    # 3. Este já estava correto!
    contratante = models.ForeignKey('contratante.UsuarioContratante', on_delete=models.CASCADE)
    data = models.DateField()
    hora = models.TimeField()
    status_serv = models.CharField(max_length=20, choices=[
        ('pendente', 'Pendente'),
        ('em_andamento', 'Em andamento'),
        ('finalizado', 'Finalizado'),
    ])
    taxa = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f'{self.servico.titulo} - {self.status_serv}'


class Avaliacao(models.Model):
    contratacao = models.OneToOneField(Contratacao, on_delete=models.CASCADE)
    nota = models.IntegerField()
    comentario = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'Avaliação {self.nota} para {self.contratacao.servico.titulo}'