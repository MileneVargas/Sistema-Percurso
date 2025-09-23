from django.test import TestCase
from django.contrib.auth import get_user_model

User = get_user_model()

class AccountsTest(TestCase):
    def test_criacao_usuario(self):
        user = User.objects.create_user(
            username="teste",
            cpf="123.456.789-00",
            email="teste@example.com",
            password="senha123",
            role="gestor"
        )
        self.assertEqual(user.cpf, "123.456.789-00")
        self.assertTrue(user.check_password("senha123"))
