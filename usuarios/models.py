from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    cpf = models.charFild('CPF', max_length=14, unique=True)
    ROLE_CHOICES = [
        ('gestor', 'Gestor'),
        ('expedidor', 'Expedidor'),
        ('motorista', 'Motorista'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='expedidor')

    USERNAME_FILD = 'cpf'
    REQUIRED_FILDS = ['username', 'email']
