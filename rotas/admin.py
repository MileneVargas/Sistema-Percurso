from django.contrib import admin
from .models import Rota

@admin.register(Rota)
class RotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'veiculo', 'numero_entregas', 'distancia_total_km', 'criado_por', 'criado_em')
    list_filter = ('criado_em',)
    search_fields = ('veiculo__placa', 'criado_por__username')
