from django.contrib import admin

from .context_processors import MODELOS

for modelo in MODELOS:
    admin.site.register(modelo)
