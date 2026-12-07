from decimal import Decimal

from django.conf import settings
from django.db import models
from django.urls import reverse


class Categoria(models.Model):
    nome = models.CharField(max_length=60)
    slug = models.SlugField(unique=True)
    ordem = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordem", "nome"]
        verbose_name_plural = "categorias"

    def __str__(self):
        return self.nome


class Produto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="produtos")
    nome = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    unidade = models.CharField(max_length=20, default="unidade", help_text="Ex.: unidade, kg, fatia")
    imagem = models.ImageField(upload_to="produtos/", blank=True)
    imagem_url = models.URLField("link da imagem", max_length=500, blank=True,
                                 help_text="Usado quando não há imagem enviada")
    disponivel = models.BooleanField(default=True)
    destaque = models.BooleanField(default=False, help_text="Aparece na página inicial")
    sai_do_forno = models.TimeField(null=True, blank=True, help_text="Horário da fornada")

    class Meta:
        ordering = ["categoria", "nome"]

    def __str__(self):
        return self.nome

    def get_absolute_url(self):
        return reverse("produto_detalhe", args=[self.slug])

    @property
    def foto(self):
        if self.imagem:
            return self.imagem.url
        return self.imagem_url


class Pedido(models.Model):
    RETIRADA = "retirada"
    ENTREGA = "entrega"
    TIPOS = [(RETIRADA, "Retirar na loja"), (ENTREGA, "Entrega em casa")]

    STATUS = [
        ("recebido", "Recebido"),
        ("preparando", "Em preparo"),
        ("pronto", "Pronto"),
        ("saiu", "Saiu para entrega"),
        ("concluido", "Concluído"),
        ("cancelado", "Cancelado"),
    ]

    TAXA_ENTREGA = Decimal("5.00")

    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="pedidos")
    tipo = models.CharField(max_length=10, choices=TIPOS, default=RETIRADA)
    horario = models.DateTimeField("retirada/entrega em")
    endereco = models.CharField(max_length=200, blank=True)
    telefone = models.CharField(max_length=20)
    observacao = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default="recebido")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"Pedido #{self.pk} - {self.cliente}"

    @property
    def subtotal(self):
        return sum((item.total for item in self.itens.all()), Decimal("0"))

    @property
    def taxa(self):
        return self.TAXA_ENTREGA if self.tipo == self.ENTREGA else Decimal("0")

    @property
    def total(self):
        return self.subtotal + self.taxa


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="itens")
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField()
    preco_unitario = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.quantidade}x {self.produto}"

    @property
    def total(self):
        return self.preco_unitario * self.quantidade
