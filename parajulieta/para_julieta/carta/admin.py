from django.contrib import admin

from .context_processors import CARTAS
from .models import Destinatario, Remetente

for modelo in [Remetente, Destinatario, *CARTAS]:
    admin.site.register(modelo)
