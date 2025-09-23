from rest_framework import viewsets
from .models import Produto, FamiliaProduto
from .serializers import ProdutoSerializer, FamiliaProdutoSerializer

class FamiliaProdutoViewSet(viewsets.ModelViewSet):
    queryset = FamiliaProduto.objects.all()
    serializer_class = FamiliaProdutoSerializer

class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
