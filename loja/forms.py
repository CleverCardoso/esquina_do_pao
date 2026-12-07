from datetime import timedelta

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils import timezone

from .models import Pedido


class CadastroForm(UserCreationForm):
    first_name = forms.CharField(label="Nome", max_length=150)
    email = forms.EmailField(label="E-mail")

    class Meta:
        model = User
        fields = ["username", "first_name", "email"]


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["tipo", "horario", "endereco", "telefone", "observacao"]
        widgets = {
            "tipo": forms.RadioSelect,
            "horario": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "observacao": forms.Textarea(attrs={"rows": 2, "placeholder": "Ex.: pão bem moreninho"}),
        }
        labels = {"tipo": "Como você quer receber?", "horario": "Horário", "endereco": "Endereço",
                  "telefone": "Telefone", "observacao": "Observação"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nome, campo in self.fields.items():
            if nome != "tipo":
                campo.widget.attrs["class"] = "form-control form-control-lg"
        self.fields["telefone"].widget.attrs["placeholder"] = "(61) 99999-0000"
        self.fields["endereco"].widget.attrs["placeholder"] = "Rua, número, bloco/apto"

    def clean_horario(self):
        horario = self.cleaned_data["horario"]
        if horario < timezone.now() + timedelta(minutes=30):
            raise forms.ValidationError("Escolha um horário com pelo menos 30 minutos de antecedência.")
        local = timezone.localtime(horario)
        if not (6 <= local.hour < 20):
            raise forms.ValidationError("Funcionamos das 6h às 20h.")
        return horario

    def clean(self):
        dados = super().clean()
        if dados.get("tipo") == Pedido.ENTREGA and not dados.get("endereco"):
            self.add_error("endereco", "Informe o endereço para entrega.")
        return dados
