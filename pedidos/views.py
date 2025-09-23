from rest_framework import viewsets
from .models import Pedido, ProdutoPedido
from .serializers import PedidoSerializer, ProdutoPedidoSerializer

class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer

class ProdutoPedidoViewSet(viewsets.ModelViewSet):
    queryset = ProdutoPedido.objects.all()
    serializer_class = ProdutoPedidoSerializer
