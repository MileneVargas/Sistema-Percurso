from rest_framework import serializers
from .models import Pedido, ProdutoPedido

class ProdutoPedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProdutoPedido
        fields = '__all__'

class PedidoSerializer(serializers.ModelSerializer):
    itens = ProdutoPedidoSerializer(many=True, read_only=True)

    class Meta:
        model = Pedido
        fields = '__all__'
