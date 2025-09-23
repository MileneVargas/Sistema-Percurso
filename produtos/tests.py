from django.test import TestCase
from .models import Produto, FamiliaProduto

class ProdutoModelTest(TestCase):
    def test_criacao_produto(self):
        familia = FamiliaProduto.objects.create(nome="Sementes")
        produto = Produto.objects.create(
            codigo=1,
            nome="Milho",
            peso=50.0,
            valor=100.00,
            familia=familia
        )
        self.assertEqual(produto.nome, "Milho")
        self.assertEqual(produto.familia.nome, "Sementes")
