from .carrinho import Carrinho


def carrinho(request):
    return {"qtd_carrinho": len(Carrinho(request))}
