from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.forms import modelform_factory
from django.http import HttpResponseRedirect
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.utils.text import Truncator
from django.views.generic import (CreateView, DeleteView, DetailView, FormView, ListView,
                                  TemplateView, UpdateView, View)

from .context_processors import CARTAS, EMOJIS
from .forms import CadastroForm, CartaForm, ContaForm, LoginForm, SenhaForm
from .models import (Agradecimento, Amor, Aniversario, BoasVindas, Condolencias,
                     Convite, Desculpa, Despedida, Destinatario, Remetente)



class IndexView(TemplateView):
    template_name = "carta/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        if user.is_authenticated and hasattr(user, "remetente"):
            resumo = []
            for m in CARTAS:
                meta = m._meta
                resumo.append((
                    meta.model_name, meta.verbose_name_plural, EMOJIS[meta.model_name],
                    m.objects.filter(remetente=user.remetente).count(),
                    m.objects.filter(destinatario=user.destinatario).count(),
                ))
            context["resumo"] = resumo
        return context


class CadastroView(FormView):
    """CREATE de Remetente + Destinatario (a pessoa é os dois)."""
    template_name = "carta/form_simples.html"
    form_class = CadastroForm
    success_url = reverse_lazy("index")
    extra_context = {"titulo": "Criar minha conta 💗", "botao": "Cadastrar"}

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("index")
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        messages.success(self.request, "Conta criada! Bem-vinda(o) ao Para Julieta 💌")
        return super().form_valid(form)


class EntrarView(LoginView):
    template_name = "carta/form_simples.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True
    extra_context = {"titulo": "Entrar 💌", "botao": "Entrar"}


class PerfilMixin(LoginRequiredMixin):
    """Exige login e carrega o Remetente/Destinatario do usuário logado."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        self.remetente = Remetente.objects.filter(user=request.user).first()
        self.destinatario = Destinatario.objects.filter(user=request.user).first()
        if self.remetente is None or self.destinatario is None:
            messages.error(request, "Esta conta não tem perfil de cartas. Cadastre-se como usuário comum.")
            return redirect("index")
        return super().dispatch(request, *args, **kwargs)


# CONTA

class ContaView(PerfilMixin, TemplateView):
    """READ da própria conta."""
    template_name = "carta/conta.html"


class ContaUpdateView(PerfilMixin, FormView):
    """UPDATE da própria conta."""
    template_name = "carta/form_simples.html"
    form_class = ContaForm
    success_url = reverse_lazy("conta")
    extra_context = {"titulo": "Editar minha conta ✏️", "botao": "Salvar"}

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["destinatario"] = self.destinatario
        return kwargs

    def get_initial(self):
        return {"nome": self.remetente.nome, "idade": self.remetente.idade}

    def form_valid(self, form):
        for perfil in (self.remetente, self.destinatario):
            perfil.nome = form.cleaned_data["nome"]
            perfil.idade = form.cleaned_data["idade"]
            perfil.save()
        messages.success(self.request, "Conta atualizada!")
        return super().form_valid(form)


class SenhaView(PerfilMixin, PasswordChangeView):
    template_name = "carta/form_simples.html"
    form_class = SenhaForm
    success_url = reverse_lazy("conta")
    extra_context = {"titulo": "Trocar senha 🔑", "botao": "Trocar senha"}

    def form_valid(self, form):
        messages.success(self.request, "Senha alterada!")
        return super().form_valid(form)


class ContaDeleteView(PerfilMixin, TemplateView):
    """DELETE da própria conta (apaga o usuário, o remetente, o destinatário e as cartas)."""
    template_name = "carta/conta_excluir.html"

    def post(self, request, *args, **kwargs):
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, "Sua conta foi excluída. Volte sempre! 🌷")
        return redirect("index")




class CartaMixin:
    """Contexto comum às telas de carta: o 'slug' é usado para montar as URLs nos templates."""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        meta = self.model._meta
        context["slug"] = meta.model_name
        context["nome"] = meta.verbose_name
        context["nome_plural"] = meta.verbose_name_plural
        context["emoji"] = EMOJIS[meta.model_name]
        return context

    def get_success_url(self):
        return reverse_lazy(f"{self.model._meta.model_name}_list")

    def visiveis(self):
        """Cartas que a pessoa enviou OU recebeu."""
        return (self.model.objects
                .filter(Q(remetente=self.remetente) | Q(destinatario=self.destinatario))
                .select_related("remetente", "destinatario").order_by("-pk"))

    def minhas(self):
        """Cartas que a pessoa enviou (só essas podem ser editadas/excluídas)."""
        return self.model.objects.filter(remetente=self.remetente)


class BaseListView(PerfilMixin, CartaMixin, ListView):
    template_name = "carta/crud_list.html"

    def get_queryset(self):
        return self.visiveis()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["linhas"] = [
            (obj,
             ["📤 Enviada" if obj.remetente_id == self.remetente.pk else "📥 Recebida",
              str(obj.remetente), str(obj.destinatario),
              Truncator(obj.texto_mensagem).chars(60)],
             obj.remetente_id == self.remetente.pk)
            for obj in context["object_list"]
        ]
        return context


class BaseDetailView(PerfilMixin, CartaMixin, DetailView):
    template_name = "carta/crud_detail.html"

    def get_queryset(self):
        return self.visiveis()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["eh_meu"] = self.object.remetente_id == self.remetente.pk
        return context


class BaseCreateView(PerfilMixin, CartaMixin, SuccessMessageMixin, CreateView):
    template_name = "carta/crud_form.html"

    def get_form_class(self):
        return modelform_factory(self.model, form=CartaForm, fields=["texto_mensagem"])

    def form_valid(self, form):
        carta = form.save(commit=False)
        # usa os métodos do UML: Remetente.escrever_carta() / enviar_carta()
        carta = self.remetente.escrever_carta(self.model, form.destinatario, carta.texto_mensagem)
        self.remetente.enviar_carta(carta)
        self.object = carta
        messages.success(self.request, f"Carta enviada para {form.destinatario.nome} 💌")
        return HttpResponseRedirect(self.get_success_url())


class BaseUpdateView(PerfilMixin, CartaMixin, SuccessMessageMixin, UpdateView):
    template_name = "carta/crud_form.html"
    success_message = "Carta atualizada!"

    def get_queryset(self):
        return self.minhas()

    def get_form_class(self):
        return modelform_factory(self.model, form=CartaForm, fields=["texto_mensagem"])

    def form_valid(self, form):
        form.instance.destinatario = form.destinatario
        return super().form_valid(form)


class BaseDeleteView(PerfilMixin, CartaMixin, SuccessMessageMixin, DeleteView):
    template_name = "carta/crud_confirm_delete.html"
    success_message = "Carta excluída."

    def get_queryset(self):
        return self.minhas()


#  Amor
class AmorListView(BaseListView):
    model = Amor


class AmorDetailView(BaseDetailView):
    model = Amor


class AmorCreateView(BaseCreateView):
    model = Amor


class AmorUpdateView(BaseUpdateView):
    model = Amor


class AmorDeleteView(BaseDeleteView):
    model = Amor


#Aniversario 
class AniversarioListView(BaseListView):
    model = Aniversario


class AniversarioDetailView(BaseDetailView):
    model = Aniversario


class AniversarioCreateView(BaseCreateView):
    model = Aniversario


class AniversarioUpdateView(BaseUpdateView):
    model = Aniversario


class AniversarioDeleteView(BaseDeleteView):
    model = Aniversario


#  Convite
class ConviteListView(BaseListView):
    model = Convite


class ConviteDetailView(BaseDetailView):
    model = Convite


class ConviteCreateView(BaseCreateView):
    model = Convite


class ConviteUpdateView(BaseUpdateView):
    model = Convite


class ConviteDeleteView(BaseDeleteView):
    model = Convite


# Agradecimento 
class AgradecimentoListView(BaseListView):
    model = Agradecimento


class AgradecimentoDetailView(BaseDetailView):
    model = Agradecimento


class AgradecimentoCreateView(BaseCreateView):
    model = Agradecimento


class AgradecimentoUpdateView(BaseUpdateView):
    model = Agradecimento


class AgradecimentoDeleteView(BaseDeleteView):
    model = Agradecimento


# Desculpa 
class DesculpaListView(BaseListView):
    model = Desculpa


class DesculpaDetailView(BaseDetailView):
    model = Desculpa


class DesculpaCreateView(BaseCreateView):
    model = Desculpa


class DesculpaUpdateView(BaseUpdateView):
    model = Desculpa


class DesculpaDeleteView(BaseDeleteView):
    model = Desculpa


# BoasVindas
class BoasVindasListView(BaseListView):
    model = BoasVindas


class BoasVindasDetailView(BaseDetailView):
    model = BoasVindas


class BoasVindasCreateView(BaseCreateView):
    model = BoasVindas


class BoasVindasUpdateView(BaseUpdateView):
    model = BoasVindas


class BoasVindasDeleteView(BaseDeleteView):
    model = BoasVindas


#Condolencias
class CondolenciasListView(BaseListView):
    model = Condolencias


class CondolenciasDetailView(BaseDetailView):
    model = Condolencias


class CondolenciasCreateView(BaseCreateView):
    model = Condolencias


class CondolenciasUpdateView(BaseUpdateView):
    model = Condolencias


class CondolenciasDeleteView(BaseDeleteView):
    model = Condolencias


# Despedida 
class DespedidaListView(BaseListView):
    model = Despedida


class DespedidaDetailView(BaseDetailView):
    model = Despedida


class DespedidaCreateView(BaseCreateView):
    model = Despedida


class DespedidaUpdateView(BaseUpdateView):
    model = Despedida


class DespedidaDeleteView(BaseDeleteView):
    model = Despedida



def csrf_falhou(request, reason=""):
    """Em vez da tela feia de 403, volta para o início com um aviso simpático."""
    messages.error(request, "Sua página ficou desatualizada (você entrou em outra aba ou voltou no navegador). "
                            "Tente de novo ou faça login novamente.")
    return redirect("index")