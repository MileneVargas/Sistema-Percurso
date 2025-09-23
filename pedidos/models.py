from django.db import models
from produtos.models import Produto

class Pedido(models.Model):
    numero_nf = models.CharFiels(max_length=50, unique=True)
    observacao = models.TextField(blank=True, null=True)
    peso_total = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    dt_pedido = models.DateField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)

class ProdutoPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE,related_name='itens')
    produto = models.ForeingKey(Produto, on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField(default=1)