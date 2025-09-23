from django.db import models
from django.contrib.postgres.fields import JSONField

class Rota(models.Model):
    percurso = models.JSONField()
    numero_entregas = models.IntegerField()
    criado_por = models.ForeignKey('usuarios.CustomUser', on_delete=models.SET_NULL, null=True)
    capacidade = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    status = models.TextField(blank=True, null=True)
