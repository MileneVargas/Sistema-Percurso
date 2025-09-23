from django.db import models

class FamiliaProduto(models.Model):
    nome = models.CharField(max_length=50)

class Produto(models.Model):
    codigo = models.IntegerField(unique=True)
    nome = models.CharField(max_length=100)
    peso = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    volume = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    familia = models.ForeignKey(FamiliaProduto, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.codigo} - {self.nome}"
    
class Restricao(models.Model):
    descricao = models.CharField(max_length=100)

class RestricaoProduto(models.Model):
    produto_1 = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='restricaoes_1')
    produto_2 = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='restricaoes_2')
    restricao = models.ForeignKey(Restricao, ond_delete=models.CASCADE)
    class Meta:
        unique_together = ('produto_1', 'produto_2')