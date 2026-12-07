from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .carrinho import Carrinho
from .forms import CadastroForm, PedidoForm
from .models import Categoria, ItemPedido, Pedido, Produto


def home(request):
    destaques = Produto.objects.filter(destaque=True, disponivel=True)[:6]
    fornadas = Produto.objects.filter(disponivel=True, sai_do_forno__isnull=False).order_by("sai_do_forno")
    return render(request, "loja/home.html", {"destaques": destaques, "fornadas": fornadas})


def cardapio(request):
    categorias = Categoria.objects.all()
    produtos = Produto.objects.filter(disponivel=True).select_related("categoria")
    atual = request.GET.get("categoria")
    busca = request.GET.get("q", "").strip()
    if atual:
        produtos = produtos.filter(categoria__slug=atual)
    if busca:
        produtos = produtos.filter(nome__icontains=busca)
    return render(request, "loja/cardapio.html", {
        "categorias": categorias, "produtos": produtos, "atual": atual, "busca": busca,
    })


def produto_detalhe(request, slug):
    produto = get_object_or_404(Produto, slug=slug, disponivel=True)
    return render(request, "loja/produto.html", {"produto": produto})


@require_POST
def carrinho_adicionar(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id, disponivel=True)
    qtd = int(request.POST.get("quantidade", 1) or 1)
    Carrinho(request).adicionar(produto, qtd, substituir="substituir" in request.POST)
    if "substituir" not in request.POST:
        messages.success(request, f"{produto.nome} adicionado ao carrinho.")
    return redirect(request.POST.get("next") or "carrinho")


@require_POST
def carrinho_remover(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    Carrinho(request).remover(produto)
    return redirect("carrinho")


def carrinho(request):
    return render(request, "loja/carrinho.html", {"carrinho": Carrinho(request)})


@login_required
def finalizar(request):
    carrinho = Carrinho(request)
    if not len(carrinho):
        messages.info(request, "Seu carrinho está vazio.")
        return redirect("cardapio")

    form = PedidoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            pedido = form.save(commit=False)
            pedido.cliente = request.user
            pedido.save()
            for item in carrinho:
                ItemPedido.objects.create(
                    pedido=pedido, produto=item["produto"],
                    quantidade=item["quantidade"], preco_unitario=item["produto"].preco,
                )
        carrinho.limpar()
        messages.success(request, f"Pedido #{pedido.pk} recebido! Acompanhe o status abaixo.")
        return redirect("pedido_detalhe", pk=pedido.pk)

    return render(request, "loja/finalizar.html", {"form": form, "carrinho": carrinho})


@login_required
def meus_pedidos(request):
    pedidos = request.user.pedidos.prefetch_related("itens__produto")
    return render(request, "loja/meus_pedidos.html", {"pedidos": pedidos})


@login_required
def pedido_detalhe(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk, cliente=request.user)
    return render(request, "loja/pedido.html", {"pedido": pedido})


def cadastro(request):
    form = CadastroForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        usuario = form.save()
        login(request, usuario)
        messages.success(request, "Conta criada! Bem-vindo(a) à Esquina do Pão.")
        return redirect(request.GET.get("next") or "home")
    return render(request, "registration/cadastro.html", {"form": form})
