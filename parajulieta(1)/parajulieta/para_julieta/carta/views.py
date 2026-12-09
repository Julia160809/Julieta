from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.utils.text import Truncator
from django.views.generic import (CreateView, DeleteView, DetailView, ListView,
                                  TemplateView, UpdateView)

from .models import (Agradecimento, Amor, Aniversario, BoasVindas, Condolencias,
                     Convite, Desculpa, Despedida, Destinatario, Remetente)


class IndexView(TemplateView):
    template_name = "carta/index.html"


class CartaMixin:
    """Contexto comum a todas as telas: nome do modelo (usado para montar as URLs)."""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        meta = self.model._meta
        context["slug"] = meta.model_name
        context["nome"] = meta.verbose_name
        context["nome_plural"] = meta.verbose_name_plural
        return context

    def get_success_url(self):
        return reverse_lazy(f"{self.model._meta.model_name}_list")


class FormEstiloMixin:
    """Aplica as classes do Bootstrap aos campos do formulário."""

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for campo in form.fields.values():
            css = "form-select" if campo.widget.__class__.__name__ == "Select" else "form-control"
            campo.widget.attrs["class"] = css
        return form


class BaseListView(CartaMixin, ListView):
    template_name = "carta/crud_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        campos = [f for f in self.model._meta.fields if f.name != "id"]
        context["colunas"] = [f.verbose_name.capitalize() for f in campos]
        context["linhas"] = [
            (obj, [Truncator(str(getattr(obj, f.name))).chars(60) for f in campos])
            for obj in context["object_list"]
        ]
        return context


class BaseDetailView(CartaMixin, DetailView):
    template_name = "carta/crud_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["campos"] = [
            (f.verbose_name.capitalize(), getattr(self.object, f.name))
            for f in self.model._meta.fields if f.name != "id"
        ]
        return context


class BaseCreateView(CartaMixin, FormEstiloMixin, SuccessMessageMixin, CreateView):
    template_name = "carta/crud_form.html"
    fields = "__all__"
    success_message = "Registro criado com sucesso!"


class BaseUpdateView(CartaMixin, FormEstiloMixin, SuccessMessageMixin, UpdateView):
    template_name = "carta/crud_form.html"
    fields = "__all__"
    success_message = "Registro atualizado com sucesso!"


class BaseDeleteView(CartaMixin, DeleteView):
    template_name = "carta/crud_confirm_delete.html"


# ---------- Remetente ----------
class RemetenteListView(BaseListView):
    model = Remetente


class RemetenteDetailView(BaseDetailView):
    model = Remetente


class RemetenteCreateView(BaseCreateView):
    model = Remetente


class RemetenteUpdateView(BaseUpdateView):
    model = Remetente


class RemetenteDeleteView(BaseDeleteView):
    model = Remetente


# ---------- Destinatario ----------
class DestinatarioListView(BaseListView):
    model = Destinatario


class DestinatarioDetailView(BaseDetailView):
    model = Destinatario


class DestinatarioCreateView(BaseCreateView):
    model = Destinatario


class DestinatarioUpdateView(BaseUpdateView):
    model = Destinatario


class DestinatarioDeleteView(BaseDeleteView):
    model = Destinatario


# ---------- Amor ----------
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


# ---------- Aniversario ----------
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


# ---------- Convite ----------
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


# ---------- Agradecimento ----------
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


# ---------- Desculpa ----------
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


# ---------- BoasVindas ----------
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


# ---------- Condolencias ----------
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


# ---------- Despedida ----------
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
