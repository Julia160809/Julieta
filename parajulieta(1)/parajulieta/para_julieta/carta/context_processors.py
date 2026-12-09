from .models import (Agradecimento, Amor, Aniversario, BoasVindas, Condolencias,
                     Convite, Desculpa, Despedida, Destinatario, Remetente)

MODELOS = [Remetente, Destinatario, Amor, Aniversario, Convite, Agradecimento,
           Desculpa, Despedida, BoasVindas, Condolencias]


EMOJIS = {
    "remetente": "🖋️", "destinatario": "💌", "amor": "💖", "aniversario": "🎂",
    "convite": "🎉", "agradecimento": "🌸", "desculpa": "🥺", "boasvindas": "🏡",
    "condolencias": "🕊️", "despedida": "👋",
}


def menu(request):
    """Disponibiliza o menu das 10 entidades em todos os templates."""
    return {
        "menu": [(m._meta.model_name, m._meta.verbose_name_plural, EMOJIS[m._meta.model_name]) for m in MODELOS]
    }
