from django.contrib import admin
from .models import Produto, FamiliaProduto, Restricao, RestricaoProduto

@admin.register(FamiliaProduto)
class FamiliaProdutoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nome', 'peso', 'valor', 'familia')
    search_fields = ('codigo', 'nome')
    list_filter = ('familia',)

@admin.register(Restricao)
class RestricaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'descricao')

@admin.register(RestricaoProduto)
class RestricaoProdutoAdmin(admin.ModelAdmin):
    list_display = ('produto_1', 'produto_2', 'restricao')
    list_filter = ('restricao',)
