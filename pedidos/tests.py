from django.test import TestCase
from produtos.models import Produto
from .models import Pedido, ProdutoPedido
from datetime import date

class PedidoModelTest(TestCase):
    def setUp(self):
        self.produto = Produto.objects.create(codigo=10, nome="Milho", peso=50.0, valor=100)

    def test_criacao_pedido_com_produto(self):
        pedido = Pedido.objects.create(
            numero_nf="NF123",
            peso_total=50.0,
            dt_pedido=date.today(),
        )
        ProdutoPedido.objects.create(pedido=pedido, produto=self.produto, quantidade=2)

        self.assertEqual(pedido.itens.count(), 1)
        self.assertEqual(pedido.itens.first().produto.nome, "Milho")
