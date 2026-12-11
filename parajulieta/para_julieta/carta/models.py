from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Remetente(models.Model):
    """Quem escreve/envia cartas. Cada usuário cadastrado é um Remetente."""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                related_name="remetente")
    nome = models.CharField(max_length=100, null=False, blank=False)
    idade = models.IntegerField(null=False, blank=False,
                                validators=[MinValueValidator(0), MaxValueValidator(120)])

    class Meta:
        verbose_name = "Remetente"
        verbose_name_plural = "Remetentes"

    def __str__(self):
        return self.nome


    def escrever_carta(self, modelo, destinatario, texto):
        """Monta uma carta do tipo `modelo` (Amor, Convite...) sem salvar ainda."""
        carta = modelo()
        carta.escrever(self, destinatario, texto)
        return carta

    def enviar_carta(self, carta):
        """Envia (salva) uma carta escrita por este remetente."""
        if carta.remetente_id != self.pk:
            raise ValueError("Só o remetente da carta pode enviá-la.")
        return carta.enviar()


class Destinatario(models.Model):
    """Quem recebe cartas. Cada usuário cadastrado também é um Destinatário.
    O nome é único para que dê para enviar uma carta digitando só o nome."""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                related_name="destinatario")
    nome = models.CharField(max_length=100, null=False, blank=False, unique=True)
    idade = models.IntegerField(null=False, blank=False,
                                validators=[MinValueValidator(0), MaxValueValidator(120)])

    class Meta:
        verbose_name = "Destinatário"
        verbose_name_plural = "Destinatários"

    def __str__(self):
        return self.nome


    def recebe_carta(self, carta):
        """Devolve a carta se ela foi endereçada a este destinatário (senão, None)."""
        return carta if carta.destinatario_id == self.pk else None

    def enviar_resposta(self, carta, texto):
        """Responde uma carta recebida: cria uma carta do mesmo tipo de volta ao remetente."""
        if self.recebe_carta(carta) is None:
            raise ValueError("Só quem recebeu a carta pode respondê-la.")
        quem_responde = self.user.remetente                 # este usuário como Remetente
        quem_recebe = carta.remetente.user.destinatario     # o remetente original como Destinatário
        resposta = quem_responde.escrever_carta(type(carta), quem_recebe, texto)
        return quem_responde.enviar_carta(resposta)


class CartaBase(models.Model):
    """Campos comuns às 8 cartas do diagrama de classes."""
    remetente = models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario = models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem = models.TextField("mensagem")

    class Meta:
        abstract = True

    def __str__(self):
        return f"{self._meta.verbose_name} de {self.remetente} para {self.destinatario}"


    def escrever(self, remetente, destinatario, texto):
        """Preenche a carta (ainda sem salvar no banco)."""
        self.remetente = remetente
        self.destinatario = destinatario
        self.texto_mensagem = texto
        return self

    def enviar(self):
        """Envia a carta, ou seja, salva no banco."""
        self.save()
        return self


class Despedida(CartaBase):
    class Meta:
        verbose_name = "Carta de despedida"
        verbose_name_plural = "Cartas de despedida"


class Amor(CartaBase):
    class Meta:
        verbose_name = "Carta de amor"
        verbose_name_plural = "Cartas de amor"


class Aniversario(CartaBase):
    class Meta:
        verbose_name = "Carta de aniversário"
        verbose_name_plural = "Cartas de aniversário"


class Convite(CartaBase):
    class Meta:
        verbose_name = "Carta de convite"
        verbose_name_plural = "Cartas de convite"


class Agradecimento(CartaBase):
    class Meta:
        verbose_name = "Carta de agradecimento"
        verbose_name_plural = "Cartas de agradecimento"


class Desculpa(CartaBase):
    class Meta:
        verbose_name = "Carta de desculpas"
        verbose_name_plural = "Cartas de desculpas"


class BoasVindas(CartaBase):
    class Meta:
        verbose_name = "Carta de boas-vindas"
        verbose_name_plural = "Cartas de boas-vindas"


class Condolencias(CartaBase):
    class Meta:
        verbose_name = "Carta de condolências"
        verbose_name_plural = "Cartas de condolências"