from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from usuarios.views import UserViewSet
from produtos.views import ProdutoViewSet, FamiliaProdutoViewSet
from pedidos.views import PedidoViewSet, ProdutoPedidoViewSet
from rotas.views import RotaViewSet

router = DefaultRouter()
router.register(r'usuarios', UserViewSet)
router.register(r'familias', FamiliaProdutoViewSet)
router.register(r'produtos', ProdutoViewSet)
router.register(r'pedidos', PedidoViewSet)
router.register(r'itens-pedido', ProdutoPedidoViewSet)
router.register(r'rotas', RotaViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]

