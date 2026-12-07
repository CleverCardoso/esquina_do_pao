from django.contrib import admin

from .models import Categoria, ItemPedido, Pedido, Produto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nome", "ordem"]
    list_editable = ["ordem"]
    prepopulated_fields = {"slug": ["nome"]}


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ["nome", "categoria", "preco", "unidade", "disponivel", "destaque", "sai_do_forno"]
    list_editable = ["preco", "disponivel", "destaque"]
    list_filter = ["categoria", "disponivel", "destaque"]
    search_fields = ["nome"]
    prepopulated_fields = {"slug": ["nome"]}


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    readonly_fields = ["produto", "quantidade", "preco_unitario"]


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ["id", "cliente", "tipo", "horario", "status", "total_formatado", "criado_em"]
    list_editable = ["status"]
    list_filter = ["status", "tipo", "horario"]
    date_hierarchy = "horario"
    inlines = [ItemPedidoInline]

    @admin.display(description="Total")
    def total_formatado(self, obj):
        return f"R$ {obj.total:.2f}".replace(".", ",")
