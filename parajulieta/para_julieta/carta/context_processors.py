from .models import (Agradecimento, Amor, Aniversario, BoasVindas, Condolencias,
                     Convite, Desculpa, Despedida)

# As 8 cartas do diagrama de classes
CARTAS = [Amor, Aniversario, Convite, Agradecimento, Desculpa, Despedida,
          BoasVindas, Condolencias]

EMOJIS = {
    "amor": "💖", "aniversario": "🎂", "convite": "🎉", "agradecimento": "🌸",
    "desculpa": "🥺", "boasvindas": "🏡", "condolencias": "🕊️", "despedida": "👋",
}


def menu(request):
    """Disponibiliza o menu dos tipos de carta em todos os templates."""
    return {
        "menu": [(m._meta.model_name, m._meta.verbose_name_plural, EMOJIS[m._meta.model_name])
                 for m in CARTAS]
    }
