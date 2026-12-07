from datetime import time
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from loja.models import Categoria, Produto

DADOS = {
    "Pães": [
        ("Pão francês", "0.90", "unidade", "Casquinha crocante, miolo macio.", True, time(6, 0)),
        ("Pão de queijo", "1.50", "unidade", "Feito com queijo meia cura mineiro.", True, time(7, 0)),
        ("Pão australiano", "14.90", "unidade", "Escuro, levemente adocicado, com mel e cacau.", False, time(10, 0)),
        ("Pão de forma integral", "12.50", "unidade", "Fatiado, com grãos.", False, None),
        ("Baguete", "7.00", "unidade", "Fermentação natural de 24h.", True, time(16, 30)),
    ],
    "Doces": [
        ("Sonho de creme", "6.50", "unidade", "Recheio de creme de baunilha.", True, None),
        ("Bolo de cenoura", "32.00", "unidade", "Com cobertura de chocolate.", False, None),
        ("Croissant", "8.50", "unidade", "Massa folhada amanteigada.", False, time(7, 30)),
    ],
    "Salgados": [
        ("Coxinha", "7.00", "unidade", "Frango com catupiry.", False, None),
        ("Esfiha de carne", "6.00", "unidade", "Aberta, temperada com limão.", False, None),
        ("Quiche de alho-poró", "9.90", "fatia", "", False, None),
    ],
    "Bebidas": [
        ("Café coado", "5.00", "copo", "Café especial do cerrado.", False, None),
        ("Suco de laranja", "8.00", "copo", "Natural, 400 ml.", False, None),
    ],
}


# Fotos do Wikimedia Commons (licenças livres, créditos no README)
IMAGENS = {
    "pao-frances": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/31/Pao_frances.jpg/960px-Pao_frances.jpg",
    "pao-de-queijo": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/50/P%C3%A3o_de_Queijo_%28Brazilian_Cheese_Bread%29.jpg/960px-P%C3%A3o_de_Queijo_%28Brazilian_Cheese_Bread%29.jpg",
    "pao-australiano": "https://upload.wikimedia.org/wikipedia/commons/d/df/Honey_Wheat_Bushman_Bread.jpg",
    "pao-de-forma-integral": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/79/Vegan_Nine_Grain_Whole_Wheat_Bread.jpg/960px-Vegan_Nine_Grain_Whole_Wheat_Bread.jpg",
    "baguete": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/12/Baguette_mie.jpg/960px-Baguette_mie.jpg",
    "sonho-de-creme": "https://upload.wikimedia.org/wikipedia/commons/7/7f/Brazilian_Cream_Doughnuts.jpg",
    "bolo-de-cenoura": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c5/Bolo_de_cenoura_com_chocolate_e_granulado.jpg/960px-Bolo_de_cenoura_com_chocolate_e_granulado.jpg",
    "croissant": "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dc/Croissants_au_beurre_%2818953292873%29.jpg/960px-Croissants_au_beurre_%2818953292873%29.jpg",
    "coxinha": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/66/Coxinha_-_iguaria_brasileira_01.jpg/960px-Coxinha_-_iguaria_brasileira_01.jpg",
    "esfiha-de-carne": "https://upload.wikimedia.org/wikipedia/commons/9/9a/Sfiha_aberta.jpg",
    "quiche-de-alho-poro": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8b/Mushroom_and_leek_quiche.jpg/960px-Mushroom_and_leek_quiche.jpg",
    "cafe-coado": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4d/Caf%C3%A9_coado.jpg/960px-Caf%C3%A9_coado.jpg",
    "suco-de-laranja": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/67/Orange_juice_1_edit1.jpg/960px-Orange_juice_1_edit1.jpg",
}


class Command(BaseCommand):
    help = "Cadastra categorias e produtos de exemplo"

    def handle(self, *args, **opts):
        for ordem, (nome_cat, produtos) in enumerate(DADOS.items()):
            cat, _ = Categoria.objects.get_or_create(slug=slugify(nome_cat), defaults={"nome": nome_cat, "ordem": ordem})
            for nome, preco, unidade, desc, destaque, forno in produtos:
                Produto.objects.update_or_create(
                    slug=slugify(nome),
                    defaults=dict(categoria=cat, nome=nome, preco=Decimal(preco), unidade=unidade,
                                  descricao=desc, destaque=destaque, sai_do_forno=forno,
                                  imagem_url=IMAGENS.get(slugify(nome), "")),
                )
        self.stdout.write(self.style.SUCCESS(f"{Produto.objects.count()} produtos cadastrados."))
