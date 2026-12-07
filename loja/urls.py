from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cardapio/", views.cardapio, name="cardapio"),
    path("produto/<slug:slug>/", views.produto_detalhe, name="produto_detalhe"),
    path("carrinho/", views.carrinho, name="carrinho"),
    path("carrinho/adicionar/<int:produto_id>/", views.carrinho_adicionar, name="carrinho_adicionar"),
    path("carrinho/remover/<int:produto_id>/", views.carrinho_remover, name="carrinho_remover"),
    path("pedido/finalizar/", views.finalizar, name="finalizar"),
    path("pedidos/", views.meus_pedidos, name="meus_pedidos"),
    path("pedidos/<int:pk>/", views.pedido_detalhe, name="pedido_detalhe"),
    path("cadastro/", views.cadastro, name="cadastro"),
]
