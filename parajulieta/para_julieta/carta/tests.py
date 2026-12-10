from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .context_processors import CARTAS
from .models import Destinatario, Remetente

User = get_user_model()


def cadastrar(client, username, nome, idade=20):
    return client.post(reverse("cadastro"), {
        "nome": nome, "idade": idade, "username": username,
        "password1": "SenhaForte#2026", "password2": "SenhaForte#2026"})


class CadastroTests(TestCase):
    def test_cadastro_cria_usuario_remetente_e_destinatario(self):
        r = cadastrar(self.client, "ana", "Ana")
        self.assertRedirects(r, reverse("index"))
        u = User.objects.get(username="ana")
        self.assertEqual(u.remetente.nome, "Ana")
        self.assertEqual(u.destinatario.nome, "Ana")

    def test_nome_repetido_nao_cadastra(self):
        cadastrar(self.client, "ana", "Ana")
        self.client.logout()
        cadastrar(self.client, "ana2", "ana")
        self.assertFalse(User.objects.filter(username="ana2").exists())

    def test_login_logout(self):
        cadastrar(self.client, "ana", "Ana")
        self.client.post(reverse("logout"))
        self.assertEqual(self.client.get(reverse("amor_list")).status_code, 302)
        r = self.client.post(reverse("login"), {"username": "ana", "password": "SenhaForte#2026"})
        self.assertRedirects(r, reverse("index"))


class CartasTests(TestCase):
    def setUp(self):
        self.ana, self.bia, self.cac = Client2(), Client2(), Client2()
        cadastrar(self.ana, "ana", "Ana"); cadastrar(self.bia, "bia", "Bia"); cadastrar(self.cac, "cac", "Cac")

    def test_crud_completo_das_8_cartas(self):
        for m in CARTAS:
            s = m._meta.model_name
            for url in (f"/{s}/", f"/{s}/novo/"):
                self.assertEqual(self.ana.get(url).status_code, 200, url)
            r = self.ana.post(f"/{s}/novo/", {"para": "bia", "texto_mensagem": "Oi"})
            self.assertRedirects(r, f"/{s}/")
            c = m.objects.get()
            self.assertEqual(c.remetente.nome, "Ana"); self.assertEqual(c.destinatario.nome, "Bia")
            self.assertEqual(self.ana.get(f"/{s}/{c.pk}/").status_code, 200)
            self.assertEqual(self.bia.get(f"/{s}/{c.pk}/").status_code, 200)   # quem recebe lê
            self.assertEqual(self.cac.get(f"/{s}/{c.pk}/").status_code, 404)   # terceiros não
            # só quem enviou edita/exclui
            for quem in (self.bia, self.cac):
                self.assertEqual(quem.get(f"/{s}/{c.pk}/editar/").status_code, 404)
                self.assertEqual(quem.post(f"/{s}/{c.pk}/excluir/").status_code, 404)
            self.ana.post(f"/{s}/{c.pk}/editar/", {"para": "Cac", "texto_mensagem": "Editada"})
            c.refresh_from_db()
            self.assertEqual(c.texto_mensagem, "Editada"); self.assertEqual(c.destinatario.nome, "Cac")
            self.assertEqual(self.ana.post(f"/{s}/{c.pk}/excluir/").status_code, 302)
            self.assertFalse(m.objects.exists())

    def test_destinatario_inexistente(self):
        r = self.ana.post("/amor/novo/", {"para": "Fulano", "texto_mensagem": "Oi"})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Não encontramos ninguém")

    def test_lista_so_mostra_minhas_cartas(self):
        self.ana.post("/amor/novo/", {"para": "Bia", "texto_mensagem": "segredo"})
        self.assertContains(self.bia.get("/amor/"), "segredo")
        self.assertNotContains(self.cac.get("/amor/"), "segredo")


class ContaTests(TestCase):
    def setUp(self):
        self.ana, self.bia = Client2(), Client2()
        cadastrar(self.ana, "ana", "Ana"); cadastrar(self.bia, "bia", "Bia")

    def test_editar_conta_atualiza_os_dois_perfis(self):
        self.ana.post(reverse("conta_update"), {"nome": "Ana Maria", "idade": 30})
        u = User.objects.get(username="ana")
        self.assertEqual((u.remetente.nome, u.destinatario.nome, u.remetente.idade), ("Ana Maria", "Ana Maria", 30))
        self.assertEqual(self.ana.get(reverse("conta")).status_code, 200)

    def test_nao_pode_usar_nome_de_outra_pessoa(self):
        self.ana.post(reverse("conta_update"), {"nome": "Bia", "idade": 30})
        self.assertEqual(User.objects.get(username="ana").remetente.nome, "Ana")

    def test_excluir_conta_nao_afeta_outras(self):
        self.ana.post("/amor/novo/", {"para": "Bia", "texto_mensagem": "oi"})
        self.assertEqual(self.ana.post(reverse("conta_delete")).status_code, 302)
        self.assertFalse(User.objects.filter(username="ana").exists())
        self.assertTrue(User.objects.filter(username="bia").exists())
        self.assertEqual(Remetente.objects.count(), 1); self.assertEqual(Destinatario.objects.count(), 1)


def Client2():
    from django.test import Client
    return Client()
