from django.test import TestCase
from usuarios.models import CustomUser
from .models import Rota

class RotaModelTest(TestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            username="gestor",
            cpf="111.222.333-44",
            password="senha123",
            role="gestor"
        )
    

    def test_criacao_rota(self):
        rota = Rota.objects.create(
            percurso={"pontos": [1,2,3]},
            numero_entregas=3,
            distancia_total_km=25.4,
            criado_por=self.user,
        )
        self.assertEqual(rota.numero_entregas, 3)
        self.assertAlmostEqual(rota.distancia_total_km, 25.4)
