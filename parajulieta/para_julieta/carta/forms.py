from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm, UserCreationForm
from django.db import transaction

from .models import Destinatario, Remetente

User = get_user_model()


class EstiloMixin:
    """Aplica as classes do Bootstrap em todos os campos."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = (
                "form-select" if isinstance(campo.widget, forms.Select) else "form-control")


class LoginForm(EstiloMixin, AuthenticationForm):
    pass


class SenhaForm(EstiloMixin, PasswordChangeForm):
    pass


class CadastroForm(EstiloMixin, UserCreationForm):
    """Cadastro: cria o usuário e, ao mesmo tempo, o Remetente e o Destinatário dele."""
    nome = forms.CharField(label="Seu nome (é ele que as pessoas digitam para te enviar cartas)",
                           max_length=100)
    idade = forms.IntegerField(label="Idade", min_value=0, max_value=120)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username",)
        labels = {"username": "Nome de usuário (para entrar)"}

    field_order = ["nome", "idade", "username", "password1", "password2"]

    def clean_nome(self):
        nome = self.cleaned_data["nome"].strip()
        if Destinatario.objects.filter(nome__iexact=nome).exists():
            raise forms.ValidationError("Já existe alguém com esse nome. Escolha outro.")
        return nome

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=True)
        nome, idade = self.cleaned_data["nome"], self.cleaned_data["idade"]
        Remetente.objects.create(user=user, nome=nome, idade=idade)
        Destinatario.objects.create(user=user, nome=nome, idade=idade)
        return user


class ContaForm(EstiloMixin, forms.Form):
    """Edita nome e idade da conta (atualiza Remetente e Destinatario juntos)."""
    nome = forms.CharField(max_length=100)
    idade = forms.IntegerField(min_value=0, max_value=120)

    def __init__(self, *args, destinatario=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.destinatario = destinatario

    def clean_nome(self):
        nome = self.cleaned_data["nome"].strip()
        outros = Destinatario.objects.filter(nome__iexact=nome).exclude(pk=self.destinatario.pk)
        if outros.exists():
            raise forms.ValidationError("Já existe alguém com esse nome. Escolha outro.")
        return nome


class CartaForm(EstiloMixin, forms.ModelForm):
    """Formulário das 8 cartas: a pessoa digita o NOME de quem vai receber."""
    para = forms.CharField(label="Para quem? (digite o nome da pessoa)", max_length=100)
    field_order = ["para", "texto_mensagem"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.destinatario = None
        self.fields["texto_mensagem"].widget.attrs["rows"] = 9
        self.fields["texto_mensagem"].widget.attrs["placeholder"] = "Escreva sua carta aqui..."
        if self.instance.pk:
            self.fields["para"].initial = self.instance.destinatario.nome

    def clean_para(self):
        nome = self.cleaned_data["para"].strip()
        self.destinatario = Destinatario.objects.filter(nome__iexact=nome).first()
        if self.destinatario is None:
            raise forms.ValidationError(
                "Não encontramos ninguém com esse nome. Confira se a pessoa já fez o cadastro.")
        return nome
