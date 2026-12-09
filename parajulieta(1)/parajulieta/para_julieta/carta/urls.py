from django.urls import path

from . import views

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),

    # Remetente
    path("remetente/", views.RemetenteListView.as_view(), name="remetente_list"),
    path("remetente/<int:pk>/", views.RemetenteDetailView.as_view(), name="remetente_detail"),
    path("remetente/novo/", views.RemetenteCreateView.as_view(), name="remetente_create"),
    path("remetente/<int:pk>/editar/", views.RemetenteUpdateView.as_view(), name="remetente_update"),
    path("remetente/<int:pk>/excluir/", views.RemetenteDeleteView.as_view(), name="remetente_delete"),

    # Destinatario
    path("destinatario/", views.DestinatarioListView.as_view(), name="destinatario_list"),
    path("destinatario/<int:pk>/", views.DestinatarioDetailView.as_view(), name="destinatario_detail"),
    path("destinatario/novo/", views.DestinatarioCreateView.as_view(), name="destinatario_create"),
    path("destinatario/<int:pk>/editar/", views.DestinatarioUpdateView.as_view(), name="destinatario_update"),
    path("destinatario/<int:pk>/excluir/", views.DestinatarioDeleteView.as_view(), name="destinatario_delete"),

    # Amor
    path("amor/", views.AmorListView.as_view(), name="amor_list"),
    path("amor/<int:pk>/", views.AmorDetailView.as_view(), name="amor_detail"),
    path("amor/novo/", views.AmorCreateView.as_view(), name="amor_create"),
    path("amor/<int:pk>/editar/", views.AmorUpdateView.as_view(), name="amor_update"),
    path("amor/<int:pk>/excluir/", views.AmorDeleteView.as_view(), name="amor_delete"),

    # Aniversario
    path("aniversario/", views.AniversarioListView.as_view(), name="aniversario_list"),
    path("aniversario/<int:pk>/", views.AniversarioDetailView.as_view(), name="aniversario_detail"),
    path("aniversario/novo/", views.AniversarioCreateView.as_view(), name="aniversario_create"),
    path("aniversario/<int:pk>/editar/", views.AniversarioUpdateView.as_view(), name="aniversario_update"),
    path("aniversario/<int:pk>/excluir/", views.AniversarioDeleteView.as_view(), name="aniversario_delete"),

    # Convite
    path("convite/", views.ConviteListView.as_view(), name="convite_list"),
    path("convite/<int:pk>/", views.ConviteDetailView.as_view(), name="convite_detail"),
    path("convite/novo/", views.ConviteCreateView.as_view(), name="convite_create"),
    path("convite/<int:pk>/editar/", views.ConviteUpdateView.as_view(), name="convite_update"),
    path("convite/<int:pk>/excluir/", views.ConviteDeleteView.as_view(), name="convite_delete"),

    # Agradecimento
    path("agradecimento/", views.AgradecimentoListView.as_view(), name="agradecimento_list"),
    path("agradecimento/<int:pk>/", views.AgradecimentoDetailView.as_view(), name="agradecimento_detail"),
    path("agradecimento/novo/", views.AgradecimentoCreateView.as_view(), name="agradecimento_create"),
    path("agradecimento/<int:pk>/editar/", views.AgradecimentoUpdateView.as_view(), name="agradecimento_update"),
    path("agradecimento/<int:pk>/excluir/", views.AgradecimentoDeleteView.as_view(), name="agradecimento_delete"),

    # Desculpa
    path("desculpa/", views.DesculpaListView.as_view(), name="desculpa_list"),
    path("desculpa/<int:pk>/", views.DesculpaDetailView.as_view(), name="desculpa_detail"),
    path("desculpa/novo/", views.DesculpaCreateView.as_view(), name="desculpa_create"),
    path("desculpa/<int:pk>/editar/", views.DesculpaUpdateView.as_view(), name="desculpa_update"),
    path("desculpa/<int:pk>/excluir/", views.DesculpaDeleteView.as_view(), name="desculpa_delete"),

    # BoasVindas
    path("boasvindas/", views.BoasVindasListView.as_view(), name="boasvindas_list"),
    path("boasvindas/<int:pk>/", views.BoasVindasDetailView.as_view(), name="boasvindas_detail"),
    path("boasvindas/novo/", views.BoasVindasCreateView.as_view(), name="boasvindas_create"),
    path("boasvindas/<int:pk>/editar/", views.BoasVindasUpdateView.as_view(), name="boasvindas_update"),
    path("boasvindas/<int:pk>/excluir/", views.BoasVindasDeleteView.as_view(), name="boasvindas_delete"),

    # Condolencias
    path("condolencias/", views.CondolenciasListView.as_view(), name="condolencias_list"),
    path("condolencias/<int:pk>/", views.CondolenciasDetailView.as_view(), name="condolencias_detail"),
    path("condolencias/novo/", views.CondolenciasCreateView.as_view(), name="condolencias_create"),
    path("condolencias/<int:pk>/editar/", views.CondolenciasUpdateView.as_view(), name="condolencias_update"),
    path("condolencias/<int:pk>/excluir/", views.CondolenciasDeleteView.as_view(), name="condolencias_delete"),

    # Despedida
    path("despedida/", views.DespedidaListView.as_view(), name="despedida_list"),
    path("despedida/<int:pk>/", views.DespedidaDetailView.as_view(), name="despedida_detail"),
    path("despedida/novo/", views.DespedidaCreateView.as_view(), name="despedida_create"),
    path("despedida/<int:pk>/editar/", views.DespedidaUpdateView.as_view(), name="despedida_update"),
    path("despedida/<int:pk>/excluir/", views.DespedidaDeleteView.as_view(), name="despedida_delete"),
]
