from decimal import Decimal

from .models import Produto

CHAVE = "carrinho"


class Carrinho:
    """Carrinho guardado na sessão: {id_produto: quantidade}."""

    def __init__(self, request):
        self.session = request.session
        self.itens = self.session.setdefault(CHAVE, {})

    def adicionar(self, produto, quantidade=1, substituir=False):
        pid = str(produto.id)
        atual = 0 if substituir else self.itens.get(pid, 0)
        nova = atual + quantidade
        if nova <= 0:
            self.itens.pop(pid, None)
        else:
            self.itens[pid] = min(nova, 99)
        self.session.modified = True

    def remover(self, produto):
        self.itens.pop(str(produto.id), None)
        self.session.modified = True

    def limpar(self):
        self.session[CHAVE] = {}
        self.session.modified = True

    def __iter__(self):
        produtos = Produto.objects.filter(id__in=self.itens.keys(), disponivel=True)
        for produto in produtos:
            qtd = self.itens[str(produto.id)]
            yield {"produto": produto, "quantidade": qtd, "total": produto.preco * qtd}

    def __len__(self):
        return sum(self.itens.values())

    @property
    def total(self):
        return sum((item["total"] for item in self), Decimal("0"))
