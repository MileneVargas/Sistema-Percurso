from django.contrib import admin
from .models import Pedido, ProdutoPedido

class ProdutoPedidoInline(admin.TabularInline):
    model = ProdutoPedido
    extra = 1

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('numero_nf', 'cliente', 'peso_total', 'dt_pedido')
    search_fields = ('numero_nf',)
    list_filter = ('dt_pedido',)
    inlines = [ProdutoPedidoInline]

@admin.register(ProdutoPedido)
class ProdutoPedidoAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'produto', 'quantidade')
    list_filter = ('produto',)
